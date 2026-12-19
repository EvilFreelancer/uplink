#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <memory>
#include <string>

#include "tosser.h"
#include "app/app.h"
#include "game/game.h"
#include "game/gameobituary.h"
#include "world/company/mission.h"
#include "world/computer/computer.h"
#include "world/computer/gatewaydef.h"
#include "world/generator/namegenerator.h"
#include "world/message.h"
#include "world/player.h"
#include "world/world.h"

struct PlotView : PlotGenerator {
    static int chapter(const PlotGenerator &p) { return p.*&PlotView::act; }
    static int sceneNumber(const PlotGenerator &p) { return p.*&PlotView::scene; }
    static int loyalty(const PlotGenerator &p) { return p.*&PlotView::playerloyalty; }
};

static void require(bool okay, const char *description)
{
    if (!okay) {
        std::fprintf(stderr, "FAIL %s\n", description);
        std::exit(1);
    }
}

static void snapshot(World &w, const char *label)
{
    auto &p = w.plotgenerator;
    std::printf("%s date=%s act=%d scene=%d loyalty=%d rev=%.2f faith=%.2f infected=%d busted=%d failed=%d uncontrolled=%d completed=0x%x\n",
                 label, w.date.GetLongString(), PlotView::chapter(p), PlotView::sceneNumber(p), PlotView::loyalty(p),
                 w.plotgenerator.GetVersion_Revelation(), w.plotgenerator.GetVersion_Faith(), p.infected.Size(),
                 p.revelation_arcbusted, p.revelation_releasefailed, p.revelation_releaseuncontrolled, p.specialmissionscompleted);
}

static void save(World &w, const char *label)
{
    auto *handle = w.GetPlayer()->handle;
    w.date.Activate();
    app->SaveGame(handle);
    w.date.DeActivate();
    const std::string source = std::string(std::getenv("HOME")) + "/.uplink/" + handle + ".usr";
    const std::string target = std::string(std::getenv("LAB_RUN")) + "/saves/" + label + ".usr";
    std::ifstream in(source, std::ios::binary);
    std::ofstream out(target, std::ios::binary);
    require(in.good() && out.good(), "open checkpoint");
    out << in.rdbuf();
    out.close();
    require(out.good() && in.good(), "write checkpoint");
    snapshot(w, label);
}

static Message *mail(World &w, const char *subject)
{
    auto &messages = w.GetPlayer()->messages;
    for (int i = 0; i < messages.Size(); ++i) {
        auto *m = messages.GetData(i);
        if (m && std::strcmp(subject, m->GetSubject()) == 0) return m;
    }
    return nullptr;
}

static void send(const char *recipient, const char *body, Data *attachment = nullptr)
{
    auto *m = new Message;
    m->SetFrom("PLAYER");
    m->SetTo(const_cast<char *>(recipient));
    m->SetSubject("Re: assignment");
    m->SetBody(const_cast<char *>(body));
    if (attachment) m->AttachData(attachment);
    std::printf("ACTION Message::Send to %s, body=%s, attachment=%s\n", recipient, body,
                attachment ? attachment->title : "none");
    m->Send();
}

static void advance(World &w, int minutes)
{
    w.date.AdvanceMinute(minutes);
    w.Update();
}

static bool hasMission(World &w, int id)
{
    auto &missions = w.GetPlayer()->missions;
    for (int i = 0; i < missions.Size(); ++i)
        if (std::strcmp(missions.GetData(i)->description, PlotGenerator::SpecialMissionDescription(id)) == 0) return true;
    return false;
}

static void actFour(World &w, int mission)
{
    auto &p = w.plotgenerator;
    if (mission == SPECIALMISSION_DARWIN) {
        auto *dest = w.GetComputer(NameGenerator::GenerateFileServerName("ARC"));
        require(dest, "Darwin destination");
        std::unique_ptr<DArray<Computer *>> computers(w.computers.ConvertToDArray());
        int files = 0;
        for (int i = 0; i < computers->Size(); ++i) {
            if (!computers->ValidIndex(i)) continue;
            auto *c = computers->GetData(i);
            if (c == dest) continue;
            for (int j = 0; j < c->databank.GetDataSize(); ++j) {
                auto *file = c->databank.GetDataFile(j);
                if (!file || !std::strstr(file->title, "-DARWIN ")) continue;
                auto *copy = new Data(file);
                copy->encrypted = 0; // Model the completed in-game decrypter task; this is a metadata flag.
                require(dest->databank.PutData(copy), "place Darwin data on ARC server");
                ++files;
                std::printf("ACTION Darwin: copied %s from %s to %s, simulated in-game decrypter\n",
                            file->title, c->name, dest->name);
            }
        }
        require(files == 9, "all nine genuine Darwin files");
        send("internal@ARC.net", PlotGenerator::SpecialMissionDescription(mission));
    } else if (mission == SPECIALMISSION_TRACER) {
        auto *server = w.GetComputer(NameGenerator::GenerateInternalServicesServerName("ARC"));
        require(server, "Tracer destination");
        std::printf("ACTION RunRevelationTracer target=%s\n", server->name);
        p.RunRevelationTracer(server->ip);
        send("internal@Arunmor.net", PlotGenerator::SpecialMissionDescription(mission));
    }
    for (int i = 0; i < 10 && !p.PlayerCompletedSpecialMission(mission); ++i) advance(w, 1);
    require(p.PlayerCompletedSpecialMission(mission), "act 4 mission checked by recipient");
    snapshot(w, "ACT4 COMPLETE");
}

static void scenario(World &w, const std::string &mode)
{
    auto &p = w.plotgenerator;
    srand(117);
    w.date.DeActivate();
    snapshot(w, "LOAD");
    if (mode == "control") {
        require(PlotView::loyalty(p) == 0, "neutral start");
        for (int i = 0; i < 40000 && PlotView::chapter(p) < 6; ++i) advance(w, 5);
        require(PlotView::chapter(p) == 6 && PlotView::loyalty(p) == 0, "neutral epilogue");
        snapshot(w, "CONTROL");
        return;
    }
    const bool arc = mode == "arc" || mode == "arc-idle";
    require(arc || mode == "aru" || mode == "aru-idle", "known branch");
    const bool idle = mode == "arc-idle" || mode == "aru-idle";
    auto *recruitmentData = w.GetPlayer()->gateway.databank.GetData("Revelation");
    std::printf("FORK maiden=%d welcome=%d counteroffer=%d gateway_revelation=%d version=%.2f\n",
                hasMission(w, SPECIALMISSION_MAIDENFLIGHT), mail(w, "Welcome to ARC") != nullptr,
                mail(w, "Counter offer from a friend") != nullptr, recruitmentData != nullptr,
                recruitmentData ? recruitmentData->version : 0.0f);
    require(recruitmentData && mail(w, "Welcome to ARC") && mail(w, "Counter offer from a friend"),
            "restore fork with two offers and Revelation saved to gateway");
    if (arc) {
        auto *server = w.GetComputer(NameGenerator::GenerateInternalServicesServerName("Arunmor"));
        require(server != nullptr, "Maiden Flight server");
        std::printf("ACTION RunRevelation Maiden Flight, target=%s version=%.2f\n", server->name, recruitmentData->version);
        p.RunRevelation(server->ip, recruitmentData->version, true);
        send("internal@ARC.net", PlotGenerator::SpecialMissionDescription(SPECIALMISSION_MAIDENFLIGHT));
    } else {
        send("internal@Arunmor.net", "I accept your counteroffer.", recruitmentData);
    }
    for (int i = 0; i < 10 && !PlotView::loyalty(p); ++i) advance(w, 1);
    require(PlotView::loyalty(p) == (arc ? -1 : 1), "game assigned branch");
    save(w, "chosen");
    int seen = 0;
    const int first = arc ? SPECIALMISSION_DARWIN : SPECIALMISSION_TRACER;
    for (int i = 0; i < 40000; ++i) {
        for (int m = first; m < first+3; ++m) {
            if (!(seen & (1<<m)) && hasMission(w, m)) {
                seen |= 1<<m;
                const char *title = PlotGenerator::SpecialMissionTitle(m);
                std::printf("MISSION offered %s\n", title);
                save(w, ("act4-" + std::to_string(m)).c_str());
                if (!idle && m == first) actFour(w, m);
            }
        }
        if (PlotView::chapter(p) == 5 && PlotView::sceneNumber(p) == 1) break;
        advance(w, 5);
    }
    require((seen & (7 << first)) == (7 << first), "all three act 4 missions were offered");
    const int final = arc ? SPECIALMISSION_GRANDTOUR : SPECIALMISSION_COUNTERATTACK;
    for (int i = 0; i < 600 && !hasMission(w, final); ++i) advance(w, 1);
    require(hasMission(w, final), "final assignment delivered");
    std::printf("MISSION offered %s\n", PlotGenerator::SpecialMissionTitle(final));
    Data *revelation = nullptr;
    if (arc) {
        auto &bank = w.GetPlayer()->gateway.databank;
        auto *attached = mail(w, "Revelation");
        require(attached && attached->GetData(), "mission mail carries attachment");
        for (int i = 0; i < bank.GetDataSize(); ++i) {
            auto *file = bank.GetDataFile(i);
            if (!file) continue;
            std::printf("INVENTORY %s version=%.2f size=%d\n", file->title, file->version, file->size);
            if (std::strcmp(file->title, "Revelation") == 0 && file->version == attached->GetData()->version)
                revelation = file;
        }
        std::printf("INVENTORY capacity=%d version_available=%d\n", w.GetPlayer()->gateway.memorysize, revelation != nullptr);
    }
    save(w, "final-start");
    bool thresholdSaved = false;
    std::unique_ptr<DArray<Computer *>> targets(w.computers.ConvertToDArray());
    int targetIndex = 0;
    auto *faithServer = arc ? nullptr : w.GetComputer(NameGenerator::GenerateFileServerName("Arunmor"));
    auto *faith = faithServer ? faithServer->databank.GetData("Faith") : nullptr;
    if (!arc && !idle) require(faith, "Faith from Arunmor file server");
    if (arc && !idle) require(revelation, "actual Grand Tour attachment");
    for (int i = 0; i < 180 && game->GameSpeed() != GAMESPEED_GAMEOVER && !p.PlayerCompletedSpecialMission(final); ++i) {
        if (!idle && arc && !p.revelation_releaseuncontrolled) {
            int launched = 0;
            for (; targetIndex < targets->Size() && launched < 2; ++targetIndex) {
                if (!targets->ValidIndex(targetIndex)) continue;
                auto *c = targets->GetData(targetIndex);
                if (!c->isrunning || c->isinfected_revelation ||
                    !(c->TYPE & (COMPUTER_TYPE_INTERNALSERVICESMACHINE | COMPUTER_TYPE_CENTRALMAINFRAME))) continue;
                std::printf("ACTION RunRevelation Grand Tour target=%s version=%.2f\n", c->name, revelation->version);
                p.RunRevelation(c->ip, revelation->version, true);
                ++launched;
                if (p.revelation_releaseuncontrolled) break;
            }
        }
        if (!idle && !arc) {
            const int preserve = p.revelation_arcbusted ? 0 : 1;
            for (int j = p.infected.Size()-1; j >= preserve; --j) {
                const std::string ip = p.infected.GetData(j);
                auto *target = w.GetVLocation(const_cast<char *>(ip.c_str()))->GetComputer();
                for (int attempt = 0; attempt < 3 && target->isinfected_revelation > 0.0f; ++attempt) {
                    std::printf("ACTION RunFaith target=%s version=%.2f attempt=%d busted=%d\n",
                                ip.c_str(), faith->version, attempt+1, p.revelation_arcbusted);
                    p.RunFaith(const_cast<char *>(ip.c_str()), faith->version, true);
                }
            }
        }
        advance(w, 1);
        if (arc && !idle && p.revelation_releaseuncontrolled && !thresholdSaved && game->GameSpeed() != GAMESPEED_GAMEOVER) {
            save(w, "threshold");
            thresholdSaved = true;
        }
    }
    snapshot(w, "FINISH");
    if (game->GameSpeed() == GAMESPEED_GAMEOVER)
        std::printf("OBITUARY %s\n", game->GetObituary()->GameOverReason());
    std::printf("RESULT final_complete=%d gameover=%d\n", p.PlayerCompletedSpecialMission(final), game->GameSpeed() == GAMESPEED_GAMEOVER);
    if (arc && idle) require(game->GameSpeed() == GAMESPEED_GAMEOVER && !p.PlayerCompletedSpecialMission(final) && p.revelation_arcbusted, "ARC loss");
    if (arc && !idle) require(p.PlayerCompletedSpecialMission(final) && p.revelation_releaseuncontrolled && game->GameSpeed() == GAMESPEED_GAMEOVER, "ARC win");
    if (!arc && !idle) {
        require(p.PlayerCompletedSpecialMission(final) && mail(w, "Revelation has been destroyed"), "Arunmor win");
        save(w, "final-won");
    }
    if (!arc && idle) require(game->GameSpeed() == GAMESPEED_GAMEOVER && !p.PlayerCompletedSpecialMission(final)
                              && p.revelation_releaseuncontrolled, "Arunmor loss");
}

extern "C" bool __real__ZN4Game9IsRunningEv(Game *self);
extern "C" bool __wrap__ZN4Game9IsRunningEv(Game *self)
{
    const bool running = __real__ZN4Game9IsRunningEv(self);
    static bool entered = false;
    if (!entered && running && self->GetWorld()) {
        entered = true;
        scenario(*self->GetWorld(), std::getenv("LAB_MODE"));
        std::puts("LAB OK");
        std::exit(0);
    }
    return running;
}

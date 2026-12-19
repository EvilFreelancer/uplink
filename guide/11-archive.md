# 11. Где искать оригинал цитаты

Для поиска реплики начните с [переводческого файла](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt). В версии 10.0 часть текстов создают генераторы [сюжета](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/plotgenerator.cpp), [новостей](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/newsgenerator.cpp) и [контрактов](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/world/generator/missiongenerator.cpp). Соседние строки кода показывают, когда именно игрок увидит фразу.

## Словарь версии 1.31

[Оригинал strings.txt](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt) относится к версии 1.31. В нём 12 666 строк с учётом пустых разделителей. Метка `en` встречается 3 005 раз, `en*` 1 975 раз, `gr` 2 706 раз. Это английские строки, помеченные как не требующие перевода фрагменты и немецкий текст соответственно. Разработчики прямо называют версию 1.31 и объясняют звёздочку в [руководстве по локализации](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/docs/language.html#L49-L67). Внутри строк встречаются буквальные `\n`, обозначающие разрыв строки в игре.

| Что искать | Переход |
|---|---|
| Продление подписки и письмо погибшего агента | [1035-1039](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L1035-L1039) |
| Покупатель списка и сообщение об убийствах | [1045-1066](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L1045-L1066) |
| Экран биржи | [2895-2901](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L2895-L2901) |
| Почему заказчик ещё не платит | [4185](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L4185) |
| Приглашение от ARC | [4666](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L4666) |
| Автоотправка через семь дней | [4794](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L4794) |
| Приговор и ретроспектива | [4991-5000](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L4991-L5000) |
| Последнее задание ARC | [5121](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L5121) |
| Шутка про Micro software | [5625](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L5625) |
| Отказ из-за судимости | [8204](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/tools/language/strings.txt#L8204) |

## Текстовые ресурсы игры

Из копии `data.dat` через штатный читатель ресурсов получены все семь текстовых файлов. Остальные три `.txt` взяты из `patch.dat` и `loading.dat` с сохранением вложенности. Это исходные данные для генераторов. Полного сценария внутри этих десяти файлов нет. [Список загружаемых архивов](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/uplink/src/uplink.cpp#L1022-L1039) и [пояснение авторов про сценарий](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/docs/quick%20source%20tour.html#L46-L53).

| Назначение | Файлы в ресурсах игры |
|---|---|
| Псевдонимы, имена и фамилии | `agentaliases.txt`, `fornames.txt`, `surnames.txt` |
| Названия компаний | `companya.txt`, `companyb.txt` |
| Десять моделей шлюзов | `gatewaydefs.txt`, строки 1-25 для ALPHA, 87-98 для TRINITY |
| Игровой словарь | `wordlist.txt` |
| Пример LAN, тема и экран загрузки | `sample.txt`, `theme.txt`, `filenames.txt` |

## Разработка, версии и наблюдения

Оригиналы от разработчиков - [readme](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/readme.txt), [лицензионный текст поставки](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/license.txt), [история изменений](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/changes.txt) и [описание модификаций](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/mods.txt). В [титрах](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/Installer/data/readme.txt#L279-L320) указаны участники разработки.

[Ранний сценарий Криса Дилея](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/revelation.doc) и [сопоставление с игрой](08-design.md). Тетради разработчиков доступны в отдельном репозитории: [первая](https://github.com/EvilFreelancer/uplink-source-code/tree/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%201), [вторая](https://github.com/EvilFreelancer/uplink-source-code/tree/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%202), [третья](https://github.com/EvilFreelancer/uplink-source-code/tree/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%203), [четвёртая](https://github.com/EvilFreelancer/uplink-source-code/tree/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%204). Авторские вступления сохранились у [первой](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%201/readme.txt), [второй](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%202/readme.txt) и [четвёртой](https://github.com/EvilFreelancer/uplink-source-code/blob/0a2dca94e3e372dad33253b56bc212a1064e13c8/other/game%20bible%204/readme.txt) тетрадей.

Для этого разбора записаны [события](archive/run/events.tsv), [суточные снимки](archive/run/days.tsv), [котировки и первая статья](archive/run/market.tsv). Описание колонок и ограничения эксперимента приведены в [журнале](09-observation.md) и [проверке рынка](10-review.md). Исходники игры, игровые архивы, полные копии тетрадей и профили игроков сюда не включены.

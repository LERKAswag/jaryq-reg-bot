# Все тексты бота

`{...}` — подстановки (имя, число и т.п.), `<b>`, `<i>`, `<a>` — разметка Telegram.

## 1. Тексты участника и общие (app/i18n/ru.yaml и en.yaml)

### start

**`start.hello`**

RU:
```text
👋 Привет! Это бот участника <b>JARYQ</b>.
```

EN:
```text
👋 Hi! This is the <b>JARYQ</b> participant bot.
```

**`start.welcome`**

RU:
```text
🎉 <b>{name}, поздравляем с прохождением отбора!</b>

Теперь ты официально в <b>JARYQ</b>, и впереди трехдневный кейс-чемпионат! Этот бот станет твоим главным проводником на время чемпионата и в прохождении бинго 🪪

📍 <b>Venue:</b> Nazarbayev University
🗓 <b>Date:</b> 29–31 января

Если тебя всё ещё нет в нашем <a href="{channel}">Telegram-канале</a>, <b>настоятельно рекомендуем</b> вступить. Все главные новости будут там!
```

EN:
```text
🎉 <b>{name}, congrats on passing the selection!</b>

You're officially in <b>JARYQ</b>, with a three-day case championship ahead! This bot will be your main guide throughout the championship and in completing the bingo 🪪

📍 <b>Venue:</b> Nazarbayev University
🗓 <b>Date:</b> January 29–31

If you still haven't joined our <a href="{channel}">Telegram channel</a>, we <b>strongly recommend</b> it. All the main news will be there!
```

**`start.welcome_menu`**

RU:
```text
<b>Что тебя ждёт в этом боте?</b>

📢 <b><i>Анонсы</i></b>, чтобы ничего не пропустить.

🙌 <b><i>Подтверждение участия</i></b>, когда подойдёт время.

✅ <b><i>Чекин</i></b> на входе за пару секунд.

Всё уже в меню ниже 👇
```

EN:
```text
<b>What's waiting for you in this bot?</b>

📢 <b><i>Announcements</i></b>, so you don't miss a thing.

🙌 <b><i>Attendance confirmation</i></b>, when the time comes.

✅ <b><i>Check-in</i></b> at the entrance in a couple of seconds.

It's all in the menu below 👇
```

**`start.channel_button`**

RU:
```text
📣 Вступить в канал
```

EN:
```text
📣 Join the channel
```

**`start.welcome_back`**

RU:
```text
👋 С возвращением, {name}! Всё в меню ниже.
```

EN:
```text
👋 Welcome back, {name}! It's all in the menu below.
```

**`start.games_hint`**

RU:
```text
🎮 <b>Пока ждёшь проект</b>, заходи в игры: фотохант и экспедиция уже открыты!
```

EN:
```text
🎮 <b>While you wait</b>, jump into the games: the photo hunt and the expedition are already open!
```

**`start.ask_contact`**

RU:
```text
👋 Привет! Это бот для участников <b>JARYQ</b>.

Если отбор уже пройден, нажми кнопку ниже, и мы сверим номер с твоей заявкой.
```

EN:
```text
👋 Hi! This bot is for <b>JARYQ</b> participants.

If you passed the selection, tap the button below and we'll match your number with your application.
```

**`start.contact_button`**

RU:
```text
📱 Поделиться контактом
```

EN:
```text
📱 Share contact
```

**`start.not_found`**

RU:
```text
😔 Не нашли тебя в списке участников.

Если это ошибка, напиши нам: {contact}
```

EN:
```text
😔 We couldn't find you on the participant list.

If this is a mistake, message us: {contact}
```

**`start.foreign_contact`**

RU:
```text
🙏 Нужен именно <b>твой</b> контакт. Отправь его кнопкой ниже.
```

EN:
```text
🙏 We need <b>your own</b> contact. Send it with the button below.
```

**`start.token_taken`**

RU:
```text
🔒 Эта заявка уже привязана к другому Telegram-аккаунту.

Если заявка твоя, напиши нам: {contact}
```

EN:
```text
🔒 This application is already linked to another Telegram account.

If it's yours, message us: {contact}
```

**`start.account_taken`**

RU:
```text
🔒 Твой Telegram уже привязан к другому участнику ({name}).

Если это ошибка, напиши нам: {contact}
```

EN:
```text
🔒 Your Telegram is already linked to another participant ({name}).

If this is a mistake, message us: {contact}
```

**`start.ambiguous`**

RU:
```text
🧐 По этому номеру нашлось несколько заявок, так что автоматически не получилось.

Напиши нам, и мы всё поправим: {contact}
```

EN:
```text
🧐 We found several applications with this number, so we couldn't link you automatically.

Message us and we'll sort it out: {contact}
```

**`start.too_many_attempts`**

RU:
```text
⏳ Слишком много попыток. Попробуй через {minutes} мин или напиши нам: {contact}
```

EN:
```text
⏳ Too many attempts. Try again in {minutes} min or message us: {contact}
```

**`start.only_registered`**

RU:
```text
🔒 Это только для участников. Нажми /start, чтобы войти.
```

EN:
```text
🔒 This is for participants only. Tap /start to get in.
```

### menu

**`menu.checkin`**

RU:
```text
✅ Отметиться
```

EN:
```text
✅ Check in
```

**`menu.title`**

RU:
```text
Меню 👇
```

EN:
```text
Menu 👇
```

**`menu.status`**

RU:
```text
👤 Мой статус
```

EN:
```text
👤 My status
```

**`menu.schedule`**

RU:
```text
🗓 Расписание
```

EN:
```text
🗓 Schedule
```

**`menu.location`**

RU:
```text
📍 Локация
```

EN:
```text
📍 Location
```

**`menu.contacts`**

RU:
```text
☎️ Контакты
```

EN:
```text
☎️ Contacts
```

**`menu.language`**

RU:
```text
🌐 English
```

EN:
```text
🌐 Русский
```

**`menu.games`**

RU:
```text
🎮 Игры
```

EN:
```text
🎮 Games
```

**`menu.games_chat`**

RU:
```text
💬 Общий чат
```

EN:
```text
💬 Group chat
```

**`menu.unknown`**

RU:
```text
🤔 Не совсем понятно. Выбери пункт в меню ниже 👇
```

EN:
```text
🤔 Didn't quite get that. Pick an item from the menu below 👇
```

**`menu.language_switched`**

RU:
```text
Язык: русский 🇷🇺
```

EN:
```text
Language: English 🇬🇧
```

### status

**`status.title`**

RU:
```text
👤 <b>Мой статус</b>
```

EN:
```text
👤 <b>My status</b>
```

**`status.name`**

RU:
```text
Имя: <b>{name}</b>
```

EN:
```text
Name: <b>{name}</b>
```

**`status.passed`**

RU:
```text
🎉 <b>Первый этап отбора пройден!</b>
Следи за новостями в нашем <a href="{channel}">Telegram-канале</a>, скоро расскажем, что дальше 🚀
```

EN:
```text
🎉 <b>First selection stage passed!</b>
Stay tuned in our <a href="{channel}">Telegram channel</a>, we'll share what's next soon 🚀
```

**`status.attendance`**

RU:
```text
Подтверждение участия: <b>{answer}</b>
```

EN:
```text
Attendance confirmation: <b>{answer}</b>
```

**`status.checkins`**

RU:
```text

<b>Чекин:</b>
```

EN:
```text

<b>Check-in:</b>
```

**`status.checked_at`**

RU:
```text
✅ {day} — {time}
```

EN:
```text
✅ {day} — {time}
```

### content

**`content.schedule`**

RU:
```text
🗓 <b>Расписание</b> появится ближе к проекту.

А пока запоминай даты: <b>29–31 января</b>, Nazarbayev University.
```

EN:
```text
🗓 <b>The schedule</b> will be here closer to the event.

For now, save the dates: <b>January 29–31</b>, Nazarbayev University.
```

**`content.location`**

RU:
```text
📍 <b>Nazarbayev University</b>
Астана, пр. Кабанбай батыра, 53

🟠 <b>29 января:</b> Orange Hall
```

EN:
```text
📍 <b>Nazarbayev University</b>
Astana, 53 Kabanbay Batyr Ave

🟠 <b>January 29:</b> Orange Hall
```

**`content.location_final`**

RU:
```text
🟢 <b>31 января:</b> Green Hall
```

EN:
```text
🟢 <b>January 31:</b> Green Hall
```

**`content.contacts`**

RU:
```text
☎️ <b>Организаторы:</b> {contact}
📣 <b>Канал:</b> {channel}
```

EN:
```text
☎️ <b>Organizers:</b> {contact}
📣 <b>Channel:</b> {channel}
```

### poll

**`poll.not_participant`**

RU:
```text
🔒 Опрос только для участников. Нажми /start, чтобы войти.
```

EN:
```text
🔒 This poll is for participants only. Tap /start to get in.
```

**`poll.closed`**

RU:
```text
⌛ Опрос уже закрыт, ответы больше не принимаем.
```

EN:
```text
⌛ The poll is closed, we're no longer taking answers.
```

**`poll.saved`**

RU:
```text
✅ Записали: {answer}. Ответ можно поменять в любой момент.
```

EN:
```text
✅ Saved: {answer}. You can change it at any time.
```

**`poll.coming`**

RU:
```text
Отлично, будем вас ждать! До скорой встречи💙
```

EN:
```text
Great, we'll be waiting for you! See you soon💙
```

**`poll.ask_reason`**

RU:
```text
Очень жаль😔 Можете подсказать причину, почему не сможете прийти?

Напишите одним сообщением.
```

EN:
```text
So sorry to hear that😔 Could you tell us why you can't make it?

Please send it in one message.
```

**`poll.skip`**

RU:
```text
Пропустить
```

EN:
```text
Skip
```

**`poll.reason_thanks`**

RU:
```text
Спасибо, до скорой встречи!🙌🏽 Если надумаете прийти, просто нажмите «🟢 Приду» в опросе выше. Будем ждать!
```

EN:
```text
Thanks, see you soon!🙌🏽 If you change your mind, just tap “🟢 I'm coming” in the poll above. We'll be waiting!
```

**`poll.reason_skipped`**

RU:
```text
Спасибо, что сообщили! Если надумаете прийти, просто нажмите «🟢 Приду» в опросе выше.
```

EN:
```text
Thanks for letting us know! If you change your mind, just tap “🟢 I'm coming” in the poll above.
```

### checkin

**`checkin.ok`**

RU:
```text
✅ <b>Есть отметка!</b> День {day}.

Удачи на хакатоне! Желаем отличного дня 🚀
```

EN:
```text
✅ <b>You're checked in!</b> Day {day}.

Good luck at the hackathon! Have a great day 🚀
```

**`checkin.already`**

RU:
```text
👌 Отметка уже есть, время: {time}.
```

EN:
```text
👌 You're already checked in, time: {time}.
```

**`checkin.expired`**

RU:
```text
⏱ QR устарел. Отсканируй экран у входа ещё раз.
```

EN:
```text
⏱ The QR code has expired. Scan the screen at the entrance again.
```

**`checkin.closed`**

RU:
```text
⚪ Чекин сейчас закрыт. Просим вас подойти к регистрационной стойке🙏
```

EN:
```text
⚪ Check-in is closed right now. Please come to the registration desk🙏
```

**`checkin.need_link`**

RU:
```text
Почти готово! Сначала привяжем аккаунт: нажми «📱 Поделиться контактом» внизу, и сразу поставим отметку.
```

EN:
```text
Almost there! Let's link your account first: tap “📱 Share contact” below, and we'll check you in right away.
```

**`checkin.too_many`**

RU:
```text
⏳ Слишком много попыток. Просим вас подойти к регистрационной стойке🙏
```

EN:
```text
⏳ Too many attempts. Please come to the registration desk🙏
```

**`checkin.ask_volunteer`**

RU:
```text
Просим вас подойти к регистрационной стойке🙏
```

EN:
```text
Please come to the registration desk🙏
```

**`checkin.not_finalist`**

RU:
```text
🏆 Второй день хакатона — только для финалистов. Если считаешь, что это ошибка, подойди к регистрационной стойке🙏
```

EN:
```text
🏆 Day 2 of the hackathon is for finalists only. If you think this is a mistake, please come to the registration desk🙏
```

**`checkin.phone_mismatch`**

RU:
```text
Номер в Telegram не совпадает с заявкой. Просим вас подойти к регистрационной стойке🙏
```

EN:
```text
Your Telegram number doesn't match your application. Please come to the registration desk🙏
```

**`checkin.scan_with_camera`**

RU:
```text
📷 Наведи камеру телефона на QR на экране у входа. Telegram откроет бота и поставит отметку.
```

EN:
```text
📷 Point your phone camera at the QR on the screen at the entrance. Telegram will open the bot and check you in.
```

### commands

**`commands.start`**

RU:
```text
Начать
```

EN:
```text
Start
```

**`commands.menu`**

RU:
```text
Показать меню
```

EN:
```text
Show the menu
```

**`commands.status`**

RU:
```text
Мой статус
```

EN:
```text
My status
```

### errors

**`errors.generic`**

RU:
```text
😔 Что-то пошло не так. Мы уже разбираемся, попробуй чуть позже.
```

EN:
```text
😔 Something went wrong. We're on it, please try again a bit later.
```

**`errors.too_fast`**

RU:
```text
⏳ Не так быстро! Подожди пару секунд.
```

EN:
```text
⏳ Slow down! Wait a couple of seconds.
```

## 2. Тексты, зашитые в коде (в основном админка, только RU)

Фразы, которые в коде склеиваются из частей, идут отдельными кусками.

### app/bot/admin_commands.py

Строка 12:
```text
Админ-меню
```

Строка 13:
```text
Найти участника: /find фамилия|телефон|email|команда
```

Строка 14:
```text
Меню участника
```

Строка 15:
```text
Выгрузка bot_status.csv
```

Строка 16:
```text
Записать статусы в Google Sheet
```

Строка 17:
```text
Редактировать расписание, локацию, контакты
```

Строка 18:
```text
Новая рассылка
```

Строка 19:
```text
Список рассылок, отмена
```

Строка 20:
```text
Опрос явки: сводка, /poll start, /poll close
```

Строка 21:
```text
Список на обзвон (CSV)
```

Строка 22:
```text
Чекин: отмечено X/Y, команды
```

Строка 23:
```text
Открыть чекин сегодня
```

Строка 24:
```text
Закрыть чекин сегодня
```

Строка 25:
```text
Дни мероприятия, окна чекина
```

Строка 26:
```text
Экран чекина и дашборд: ссылки, on/off
```

Строка 27:
```text
Подозрительные события
```

Строка 28:
```text
Задать день: /day 14.11 08:00-13:00 День 1
```

Строка 29:
```text
Импорт участников (CSV или Google Sheet)
```

Строка 30:
```text
Назначить команды (CSV team_name,email)
```

Строка 31:
```text
Автоимпорт из Google Sheet: on/off
```

Строка 32:
```text
Добавить: /addadmin <id|@username> <admin|volunteer>
```

Строка 33:
```text
Убрать: /removeadmin <id|@username>
```

Строка 34:
```text
Список админов и волонтёров
```

Строка 35:
```text
Последние действия админов
```

### app/bot/albums.py

Строка 38:
```text
✅ Готово
```

Строка 47:
```text
Альбом не найден, пришли его ещё раз
```

Строка 50:
```text
В альбоме больше {ALBUM_LIMIT} файлов, Telegram столько не отправит
```

Строка 52:
```text
Файлы нельзя смешивать с фото и видео в одном альбоме
```

### app/bot/checkin_flow.py

Строка 32:
```text
🏆 <b>Не финалист сканирует QR</b> ({html.escape(result.day.label)})
{html.escape(participant.full_name)} · {html.escape(participant_team_name(participant))} · {html.escape(who)}
Почта: {html.escape(participant.email)}
Отметки нет, его направили к стойке. Если он финалист — добавьте почту во вкладку «Финал (BOT)» или отметьте вручную через /find.
```

### app/bot/errors.py

Строка 32:
```text
⚠️ <b>Ошибка в боте</b>
update_id: {update_id}
user_id: {user_id}
```

### app/bot/handlers/admin_broadcast.py

Строка 43:
```text
черновик
```

Строка 44:
```text
запланирована
```

Строка 45:
```text
идёт
```

Строка 46:
```text
завершена
```

Строка 47:
```text
отменена
```

Строка 83:
```text
➕ Новая рассылка
```

Строка 84:
```text
📄 Шаблон: {t.title[:40]}
```

Строка 85:
```text
📣 <b>Рассылка</b>
Список и отмена: /broadcasts
```

Строка 93:
```text
Пришли сообщение рассылки одним сообщением: текст с форматированием или фото/видео/документ с подписью.
<code>{name}</code> в тексте заменится на имя участника.
Отмена: /cancel
```

Строка 103:
```text
Шаблон не найден
```

Строка 127:
```text
Отменено.
```

Строка 139:
```text
Добавить кнопки-ссылки? Пришли строки вида
<code>Регистрация | https://example.com</code>
(по одной кнопке на строку)
```

Строка 140:
```text
Без кнопок
```

Строка 148:
```text
Подпись длиннее {CAPTION_LIMIT} символов
```

Строка 153:
```text
Альбом ({len(items)})
```

Строка 155:
```text
🖼 Альбом собран: {len(items)} шт.
```

Строка 164:
```text
🖼 Получаю альбом. Когда загрузятся все картинки, нажми «Готово».
```

Строка 175:
```text
Нужен текст, фото, видео или документ.
```

Строка 180:
```text
Слишком длинно: {len(text)} символов, максимум {limit}{' для подписи к медиа' if media_type else ''}.
```

Строка 180:
```text
 для подписи к медиа
```

Строка 183:
```text
медиа
```

Строка 203:
```text
❌ {html.escape(str(exc))}. Попробуй ещё раз или нажми «Без кнопок».
```

Строка 223:
```text
👥 Все привязанные
```

Строка 224:
```text
🟢 Придут
```

Строка 224:
```text
🔴 Не смогут
```

Строка 225:
```text
🟡 Думают
```

Строка 225:
```text
🙈 Не ответили
```

Строка 228:
```text
Отмечены · {d.label}
```

Строка 228:
```text
Не отмечены · {d.label}
```

Строка 229:
```text
💌 «Ждём тебя»: придут, но не отмечены · {d.label}
```

Строка 230:
```text
🏆 Финалисты
```

Строка 233:
```text
🏆 Финалисты, не отмечены · {d.label}
```

Строка 234:
```text
🏷 Конкретная команда
```

Строка 234:
```text
🧍 Без команды
```

Строка 235:
```text
👥 Кастом
```

Строка 235:
```text
🧪 Тест: только мне
```

Строка 236:
```text
Кому отправляем?
```

Строка 268:
```text
Как называется команда? (можно часть названия)
```

Строка 280:
```text
Не нашёл такую команду, попробуй ещё раз.
```

Строка 284:
```text
Выбери команду:
```

Строка 292:
```text
👥 <b>Кастом</b>
Пришли, кому отправить: @username, почты или телефоны — через запятую или каждый с новой строки.
```

Строка 302:
```text
 и ещё {len(people) - CUSTOM_SHOW}
```

Строка 309:
```text
Черновик потерян, начни заново: /broadcast
```

Строка 313:
```text
👥 <b>Кастом</b>: нашёл {len(pick.participants)}, получат {len(reachable)}.
```

Строка 315:
```text
✅ Получат: {_names(reachable)}
```

Строка 317:
```text
⏳ Не открыли бота или заблокировали его, не получат: {_names(unreachable)}
```

Строка 319:
```text
❓ Не нашёл среди прошедших:
```

Строка 321:
```text

Некому отправлять. Пришли другой список или нажми «🔁 Другой сегмент».
```

Строка 322:
```text
🔁 Другой сегмент
```

Строка 336:
```text
Черновик потерян, начни заново: /broadcast
```

Строка 348:
```text
👀 <b>Так увидят участники:</b>
```

Строка 349:
```text
Аружан
```

Строка 354:
```text

🧪 <b>TEST_MODE включён</b>: на самом деле получат только админы.
```

Строка 356:
```text
Сегмент: {html.escape(description)}
Получателей: <b>{count}</b>{test}
```

Строка 358:
```text
🚀 Отправить сейчас
```

Строка 359:
```text
🕒 Запланировать
```

Строка 359:
```text
💾 В шаблоны
```

Строка 360:
```text
🔁 Другой сегмент
```

Строка 360:
```text
✖️ Отмена
```

Строка 375:
```text
Эта рассылка уже запущена или отменена
```

Строка 381:
```text
🚀 Рассылка #{b.id} запущена: {total} получателей. Отчёт придёт по завершении. Отменить: /broadcasts
```

Строка 389:
```text
Когда отправить? Время Астаны, формат <code>ДД.ММ ЧЧ:ММ</code>, например <code>13.11 10:00</code>
```

Строка 407:
```text
Не понял время. Формат: <code>ДД.ММ ЧЧ:ММ</code>
```

Строка 410:
```text
Это время уже прошло. Укажи будущее.
```

Строка 414:
```text
Черновик потерян, начни заново: /broadcast
```

Строка 421:
```text
🕒 Рассылка #{b.id} запланирована на {when} (Астана). Отменить: /broadcasts
```

Строка 428:
```text
Черновик потерян
```

Строка 441:
```text
💾 Сохранено в шаблоны. Рассылку можно отправить или запланировать.
```

Строка 450:
```text
✖️ Черновик удалён.
```

Строка 467:
```text
Рассылок ещё не было. Создать: /broadcast
```

Строка 469:
```text
📣 <b>Последние рассылки</b>
```

Строка 474:
```text
 · ✅{s.get('sent', '…')} 🚫{s.get('blocked', 0)} ❌{s.get('failed', 0)} из {s.get('total', '?')}
```

Строка 477:
```text
⛔ Отменить #{b.id}
```

Строка 485:
```text
Уже завершена или отменена
```

Строка 489:
```text
⛔ Рассылка #{b.id} отменена. Успели отправить: {s.get('sent', 0)}.
```

### app/bot/handlers/admin_content.py

Строка 29:
```text
🗓 Расписание
```

Строка 29:
```text
📍 Локация
```

Строка 29:
```text
☎️ Контакты
```

Строка 53:
```text
📝 Какую страницу редактируем?
```

Строка 64:
```text
задан админом
```

Строка 64:
```text
текст по умолчанию
```

Строка 65:
```text

Для локации можно также прислать геоточку (📎 → Геопозиция).
```

Строка 66:
```text
Сейчас ({origin}):
```

Строка 68:
```text
Отмена
```

Строка 70:
```text
🗑 Убрать картинки
```

Строка 72:
```text
↩️ Вернуть текст по умолчанию
```

Строка 74:
```text
Пришли новый текст для «{TITLES[key]}» ({LANG_FLAGS[lang]}) одним сообщением — форматирование сохранится. Можно прислать картинку или альбом, текст тогда пиши в подписи.{extra}
```

Строка 85:
```text
Геоточка нужна только для страницы «Локация». Пришли текст.
```

Строка 88:
```text
📍 Точка обновлена. Пришли текст или нажми «Сохранить».
```

Строка 94:
```text
👀 <b>Предпросмотр:</b>
```

Строка 96:
```text
Сохранить?
```

Строка 103:
```text
Слишком длинно ({len(text)} символов), максимум {MAX_TEXT}.
```

Строка 114:
```text
🖼 Получаю картинки. Когда загрузятся все, нажми «Готово».
```

Строка 145:
```text
✅ Сохранить
```

Строка 145:
```text
Отмена
```

Строка 171:
```text
✅ «{html.escape(TITLES[key])}» ({LANG_FLAGS[lang]}) сохранено. Участники уже видят новую версию.
```

Строка 183:
```text
↩️ «{html.escape(TITLES[key])}» ({LANG_FLAGS[lang]}): вернул текст по умолчанию.
```

Строка 190:
```text
Отменено, ничего не изменилось.
```

### app/bot/handlers/admin_import.py

Строка 34:
```text
Пришли CSV-файл с подписью <code>/import</code> (или ответь <code>/import</code> на сообщение с файлом).
Нужны колонки как в форме (Full name, Email, Phone, …) и колонка отбора <code>{selected}</code>. Если в файле только отобранные — подпись <code>/import all</code>.
```

Строка 50:
```text
Файл больше 5 МБ — это точно таблица заявок?
```

Строка 65:
```text
🔒 Включён режим мероприятия: импорт файлов заблокирован. Выключить можно в разделе «✅ Чекин».
```

Строка 75:
```text
⏳ Читаю Google Sheet…
```

Строка 83:
```text
❌ Импорт отменён, ничего не записано.
{html.escape(str(exc))}
```

Строка 87:
```text
❌ {html.escape(str(exc))}
Бот работает дальше, попробуй позже.
```

Строка 112:
```text
Пришли CSV с колонками <code>team_name,email</code> и подписью <code>/import_teams</code>.
```

Строка 118:
```text
❌ Ничего не записано.
{html.escape(str(exc))}
```

Строка 131:
```text
📤 Участников: {len(tables[0].rows)}. Листы по дням чекина — внутри. Колонка «Ссылка-приглашение» — для писем.
```

Строка 140:
```text
Google Sheet пока не подключён. Выгрузка в файл: /export
```

Строка 147:
```text
✅ Лист «{html.escape(settings.sheet_status_worksheet)}» обновлён: {count} строк.
```

Строка 157:
```text

(Google Sheet не подключён — автоимпорт начнёт работать после подключения.)
```

Строка 159:
```text
Автоимпорт из Google Sheet каждые {settings.auto_import_minutes} мин: <b>{'включён' if enabled else 'выключен'}</b>.
Переключить: <code>/autoimport on</code> или <code>/autoimport off</code>{note}
```

Строка 160:
```text
включён
```

Строка 160:
```text
выключен
```

### app/bot/handlers/admin_panel.py

Строка 28:
```text
суперадмин
```

Строка 28:
```text
админ
```

Строка 28:
```text
волонтёр
```

Строка 42:
```text
Кого ищем? Фамилия, имя, телефон, email, @username или команда.
```

Строка 56:
```text
Формат: <code>/addadmin &lt;id|@username&gt; &lt;admin|volunteer&gt;</code>
Суперадмины задаются только переменной SUPERADMIN_IDS.
```

Строка 63:
```text
Не знаю такого username. Пусть человек сначала напишет боту /start, или укажи числовой Telegram ID (узнать: @userinfobot).
```

Строка 68:
```text
Это суперадмин из SUPERADMIN_IDS — его роль не меняется командой.
```

Строка 79:
```text
 (было: {ROLE_TITLES[previous]})
```

Строка 80:
```text
✅ {who} теперь {ROLE_TITLES[role]}{change}.
```

Строка 82:
```text
🛠 Тебе выдана роль «{ROLE_TITLES[role]}» в боте JARYQ. Меню: /admin
```

Строка 84:
```text
ℹ️ Сообщить человеку не удалось: он ещё не открывал бота. Роль уже действует.
```

Строка 94:
```text
Формат: <code>/removeadmin &lt;id|@username&gt;</code>
```

Строка 97:
```text
Суперадмина можно убрать только из переменной SUPERADMIN_IDS.
```

Строка 101:
```text
Такого админа или волонтёра нет.
```

Строка 106:
```text
✅ Роль «{ROLE_TITLES[removed.role]}» снята.
```

Строка 111:
```text
👥 <b>Команда бота</b>
```

Строка 111:
```text
Суперадмины (SUPERADMIN_IDS):
```

Строка 116:
```text

Админы:
```

Строка 116:
```text

Волонтёры:
```

Строка 130:
```text
Журнал пуст.
```

Строка 132:
```text
🧾 <b>Последние действия</b>
```

Строка 145:
```text
Никого не нашёл по «{html.escape(query)}». Попробуй фамилию, телефон или email.
```

Строка 150:
```text

Показаны первые 10 — уточни запрос.
```

Строка 151:
```text
Нашёл: {len(found)}{more}
```

Строка 159:
```text
Кого ищем? Фамилия, имя, телефон, email, @username или команда.
```

Строка 175:
```text
📞 Результат обзвона
```

Строка 177:
```text
🔓 Отвязать Telegram
```

Строка 185:
```text
Участник не найден
```

Строка 202:
```text
Уже не привязан
```

Строка 205:
```text
Отвязать Telegram от <b>{html.escape(p.full_name)}</b>? Человек сможет войти заново, нажав /start.
```

Строка 207:
```text
Да, отвязать
```

Строка 207:
```text
Отмена
```

Строка 218:
```text
Уже не привязан
```

Строка 221:
```text
🔓 Telegram <code>{old_id}</code> отвязан от {html.escape(p.full_name)}.
```

Строка 227:
```text
Отменено.
```

### app/bot/handlers/admin_ui.py

Строка 50:
```text
суперадмин
```

Строка 50:
```text
админ
```

Строка 50:
```text
волонтёр
```

Строка 51:
```text
🛠 Админка
```

Строка 70:
```text
« Главное меню
```

Строка 97:
```text
👥 Участники
```

Строка 97:
```text
✅ Чекин
```

Строка 98:
```text
📣 Рассылки и опрос
```

Строка 98:
```text
📝 Контент
```

Строка 99:
```text
🔎 Найти участника
```

Строка 101:
```text
⚙️ Команда бота и журнал
```

Строка 108:
```text
🛠 <b>Админка</b> · роль: {ROLE_TITLES[role]}
```

Строка 139:
```text
подключён, доступ — у всех из вкладки «{settings.sheet_applications_worksheet}»
```

Строка 141:
```text
не подключён — работаем через файлы
```

Строка 144:
```text
👥 <b>Участники</b>
Отобрано: <b>{total}</b>, открыли бота: <b>{linked}</b>
Google Sheet: {sheet}
```

Строка 145:
```text

Автоимпорт: {'вкл' if auto else 'выкл'}
```

Строка 145:
```text
вкл
```

Строка 145:
```text
выкл
```

Строка 153:
```text
📥 Импорт отобранных (файл)
```

Строка 154:
```text
📥 Импорт всех из файла
```

Строка 154:
```text
👥 Команды из файла
```

Строка 156:
```text
🔄 Забрать «{settings.sheet_applications_worksheet}» сейчас
```

Строка 157:
```text
📊 Выгрузить Excel
```

Строка 159:
```text
🔄 Обновить Google Sheet сейчас
```

Строка 162:
```text
🤖 Автоимпорт: {'выключить' if auto else 'включить'}
```

Строка 162:
```text
выключить
```

Строка 162:
```text
включить
```

Строка 168:
```text
Пришли таблицу кандидатов (CSV или Excel). Импортирую тех, у кого в колонке «Состояние» стоит «Прошёл отбор» (или Selected = yes).
```

Строка 170:
```text
Пришли файл, где <b>все</b> строки — отобранные участники (CSV или Excel). Колонка отбора не нужна.
```

Строка 171:
```text
Пришли файл с колонками <code>team_name</code> и <code>email</code> (CSV или Excel).
```

Строка 178:
```text
🔒 Включён режим мероприятия. Выключить можно в разделе «✅ Чекин».
```

Строка 189:
```text
Отмена
```

Строка 206:
```text
❌ Ничего не записано.
{html.escape(str(exc))}
```

Строка 210:
```text
👥 К участникам
```

Строка 215:
```text
Файл больше 5 МБ — это точно таблица?
```

Строка 242:
```text
Что сделать с этим файлом?
```

Строка 244:
```text
📥 Импорт отобранных («Прошёл отбор»)
```

Строка 245:
```text
📥 Импорт всех строк
```

Строка 245:
```text
👥 Это команды
```

Строка 256:
```text
Файл не найден — пришли его ещё раз
```

Строка 258:
```text
Импортирую…
```

Строка 271:
```text
Читаю Google Sheet…
```

Строка 291:
```text
📊 Листы: {tabs}.
В «{tables[0].name}» колонка «Ссылка-приглашение» — для писем.
```

Строка 299:
```text
Обновляю Google Sheet…
```

Строка 305:
```text
✅ Google Sheet обновлён: {count} участников, вкладки по дням чекина тоже.
```

Строка 328:
```text
✅ <b>Чекин</b>
Сегодня не день мероприятия.

{listing}
```

Строка 331:
```text
✅ <b>Чекин сегодня</b>
{_fmt_day(day, tz)}
Отмечено: <b>{stats.checked}</b> из {stats.total} · команд в полном составе: {len(stats.teams_full)}
```

Строка 345:
```text
⚪ Закрыть чекин
```

Строка 347:
```text
🟢 Открыть чекин сейчас
```

Строка 348:
```text
🖥 Экран:
```

Строка 348:
```text
выключить
```

Строка 348:
```text
включить
```

Строка 349:
```text
📊 Статистика по командам
```

Строка 349:
```text
📅 Дни
```

Строка 352:
```text
🔒 Режим мероприятия: {'включён' if locked else 'выключен'}
```

Строка 352:
```text
включён
```

Строка 352:
```text
выключен
```

Строка 354:
```text
🧹 Сбросить отметки и привязки (тест)
```

Строка 356:
```text
🧪 Тест бинго
```

Строка 359:
```text
🚨 Подозрительное
```

Строка 359:
```text
🔄 Обновить
```

Строка 368:
```text
Сегодня нет дня мероприятия — добавь его в «📅 Дни»
```

Строка 373:
```text
Не задан CHECKIN_SECRET — коды QR не будут работать
```

Строка 411:
```text
📅 <b>Дни мероприятия</b>
```

Строка 415:
```text
🗑 Удалить
```

Строка 416:
```text
➕ Добавить день
```

Строка 417:
```text
« Чекин
```

Строка 423:
```text
14.11 08:00-13:00 День 1
```

Строка 431:
```text
Пришли дату, окно чекина и название одним сообщением, например:
<code>{html.escape(example)}</code>
Если дата уже есть — поменяю окно и название.
```

Строка 433:
```text
Отмена
```

Строка 449:
```text
📅 Дни
```

Строка 456:
```text
Уже удалён
```

Строка 461:
```text
🗑 Удалить день «{html.escape(day.label)}» ({day.date})? Отметок в нём: {count} — они тоже удалятся.
```

Строка 462:
```text
Да, удалить
```

Строка 462:
```text
Отмена
```

Строка 475:
```text
🗑 День «{html.escape(label)}» удалён, отметок удалено: {removed}.
```

Строка 490:
```text
🧪 <b>Тест бинго</b>
Бот игр получит событие «отметился на входе» только для одного аккаунта. Настоящей отметки нет: ни в таблице, ни в «Моём статусе», ни у делегатов ничего не появится.

Пришли @username или Telegram ID тестового аккаунта. Он не должен быть OC в боте игр: OC видят бинго всегда.
```

Строка 494:
```text
Отмена
```

Строка 504:
```text
Не нашёл такого. Пришли Telegram ID (цифрами) или @username того, кто уже писал боту.
```

Строка 508:
```text
Нет ни одного дня мероприятия — не за что отметить.
```

Строка 515:
```text
🧪 Тестовый доступ к бинго отправлен для {html.escape(who)} (как будто отметился: {html.escape(day.label)}).
Через несколько секунд открой бот игр с этого аккаунта: в меню должна появиться «🎲 Бинго» (если приём бинго включён). После проверки убери доступ кнопкой ниже.
```

Строка 518:
```text
🧹 Убрать тестовый доступ
```

Строка 529:
```text
🧹 Тестовый доступ убран
```

Строка 542:
```text
🔒 Режим мероприятия включён: сбросы, удаление дней и импорт файлов заблокированы, удаление строки из таблицы не закрывает человеку вход.
```

Строка 543:
```text
🔓 Режим мероприятия выключен.
```

Строка 558:
```text
Сегодня — «{day.label}» ({await checkin_service.checkins_count(session, day.id)})
```

Строка 559:
```text
Все дни ({total})
```

Строка 560:
```text
🔗 Отвязать Telegram у всех ({await linked_count(session)})
```

Строка 561:
```text
« Чекин
```

Строка 564:
```text
🧹 <b>Сброс для тестов</b>

<b>Отметки:</b> удалятся, участники смогут отметиться заново, в боте игр у них снова закроется бинго.
<b>Привязки:</b> бот забудет, кто уже заходил, и на следующий /start снова проверит человека и поздравит с прохождением отбора.

Сброс отметок не трогает привязки, сброс привязок не трогает отметки. Ответы на опрос остаются в обоих случаях.
```

Строка 577:
```text
Точно отвязать Telegram у <b>всех</b> ({await linked_count(session)})? Это нельзя отменить: каждому придётся снова нажать /start.
```

Строка 579:
```text
Да, отвязать всех
```

Строка 579:
```text
Отмена
```

Строка 589:
```text
🔗 Отвязано аккаунтов: <b>{removed}</b>.
```

Строка 589:
```text
« Чекин
```

Строка 595:
```text
за сегодня
```

Строка 595:
```text
за <b>все дни</b>
```

Строка 598:
```text
Точно удалить все отметки {what}? Это нельзя отменить.
```

Строка 599:
```text
Да, сбросить
```

Строка 599:
```text
Отмена
```

Строка 612:
```text
Сегодня нет дня мероприятия
```

Строка 617:
```text
🧹 Сброшено отметок: <b>{removed}</b>.
```

Строка 617:
```text
« Чекин
```

Строка 628:
```text
Опрос явки ещё не запускали.
```

Строка 629:
```text
Опрос явки #{poll.id}: {'идёт' if poll_service.is_open(poll) else 'закрыт'}.
```

Строка 629:
```text
идёт
```

Строка 629:
```text
закрыт
```

Строка 632:
```text

✅ Анонс и опрос уже разосланы.
```

Строка 633:
```text

🕒 Анонс и опрос уйдут автоматически {planned}, один раз, без напоминаний.
```

Строка 633:
```text
%d.%m в %H:%M
```

Строка 636:
```text
➕ Новая рассылка
```

Строка 636:
```text
📄 Последние рассылки
```

Строка 637:
```text
📋 Сводка опроса
```

Строка 640:
```text
⏹ Закрыть опрос
```

Строка 642:
```text
▶️ Запустить опрос «Придёшь?»
```

Строка 644:
```text
🧪 Показать анонс и опрос только мне
```

Строка 645:
```text
📞 Список на обзвон
```

Строка 645:
```text
👥 Опрос по командам
```

Строка 647:
```text
📣 <b>Рассылки и опрос</b>
{poll_line}
```

Строка 662:
```text
Опрос ещё не запускали
```

Строка 666:
```text
📞 Обзвон
```

Строка 666:
```text
👥 По командам
```

Строка 666:
```text
« Назад
```

Строка 674:
```text
Настоящий опрос уже разослан, тест закрыл бы его.
```

Строка 678:
```text
🧪 Сейчас придут анонс и опрос, только тебе.
```

Строка 684:
```text
🕒 Опрос уходит автоматически ({settings.attendance_poll_at}, один раз).
```

Строка 686:
```text

🧪 TEST_MODE: опрос получат только админы.
```

Строка 689:
```text
▶️ Разослать всем привязанным участникам опрос «Ты придёшь?» с кнопками «Приду / Не смогу / Пока думаю»?
Перед опросом всем автоматически уйдёт анонс о JARYQ, опрос придёт сразу за ним.
Тем, кто не ответил или ответил «Пока думаю», через 6 часов придёт одно напоминание.{test}
```

Строка 692:
```text
Да, запустить
```

Строка 692:
```text
Отмена
```

Строка 699:
```text
🕒 Опрос уходит автоматически ({settings.attendance_poll_at}, один раз).
```

Строка 703:
```text
Опрос уже идёт
```

Строка 710:
```text
📋 Опрос #{poll.id} запущен: {b.stats.get('total', 0)} получателей. Сначала анонс, сразу за ним опрос. Сводка обновляется по кнопке.
```

Строка 711:
```text
📋 Сводка
```

Строка 711:
```text
« Назад
```

Строка 740:
```text
⚙️ <b>Команда бота</b>
```

Строка 740:
```text
Суперадмины (из настроек):
```

Строка 745:
```text
✖️ Убрать {who}
```

Строка 747:
```text
Админов и волонтёров пока нет.
```

Строка 748:
```text
➕ Добавить админа или волонтёра
```

Строка 749:
```text
🧾 Журнал действий
```

Строка 749:
```text
🚨 Подозрительное
```

Строка 758:
```text
Пришли @username или числовой Telegram ID человека. Username сработает, если человек уже писал боту (пусть нажмёт /start). ID можно узнать у @userinfobot.
```

Строка 760:
```text
Отмена
```

Строка 769:
```text
Не знаю такого username. Пусть человек нажмёт /start у бота, или пришли числовой ID.
```

Строка 772:
```text
Это суперадмин из настроек — его роль не меняется.
```

Строка 779:
```text
Какая роль для {html.escape(who)}?
```

Строка 781:
```text
Админ
```

Строка 781:
```text
Волонтёр
```

Строка 782:
```text
Отмена
```

Строка 793:
```text
Начни заново: «➕ Добавить»
```

Строка 802:
```text
🛠 Тебе выдана роль «{ROLE_TITLES[role]}» в боте JARYQ. Нажми «{ADMIN_BUTTON}».
```

Строка 805:
```text
ℹ️ Сообщить человеку не удалось — он ещё не открывал бота. Роль уже действует.
```

### app/bot/handlers/checkin.py

Строка 76:
```text
✅ Отметить: {day.label}
```

Строка 78:
```text
↩️ Отменить чекин: {day.label}
```

Строка 87:
```text
Сегодня нет дня мероприятия
```

Строка 95:
```text
Уже отмечен в {at}
```

Строка 97:
```text
 · команда {result.team_present}/{result.team_total}
```

Строка 98:
```text

⚠️ Его нет в списке финалистов (вкладка «Финал (BOT)»).
```

Строка 99:
```text
✅ {html.escape(p.full_name)} отмечен(а): {html.escape(day.label)}{team}{warn}
```

Строка 108:
```text
Чекина нет
```

Строка 111:
```text
↩️ Чекин {html.escape(p.full_name)} за {html.escape(day.label)} отменён (записано в журнал).
```

Строка 119:
```text
🟢 открыт
```

Строка 119:
```text
🟡 включён, вне окна
```

Строка 119:
```text
⚪ закрыт
```

Строка 120:
```text
 · экран выключен
```

Строка 122:
```text
{day.date} «{html.escape(day.label)}»: окно {day.checkin_opens_at.astimezone(tz)}–{day.checkin_closes_at.astimezone(tz)}, {state}{screen}
```

Строка 131:
```text
📅 <b>Дни мероприятия</b>
```

Строка 133:
```text

Изменить: <code>/day 14.11 08:00-13:00 День 1</code> (суперадмин)
Открыть/закрыть сегодня: /checkin_open, /checkin_close
Экран: <code>/screen on|off</code>
```

Строка 144:
```text
{html.escape(str(exc))}
Например: <code>/day 14.11 08:00-13:00 День 1</code>
```

Строка 154:
```text
Сегодня нет дня мероприятия. Список: /days
```

Строка 157:
```text
⚠️ Не задан CHECKIN_SECRET — коды QR не будут работать.
```

Строка 162:
```text
🟢 Чекин открыт: {_fmt_day(day, ZoneInfo(settings.timezone))}
Экран: {_screen_url(settings)}
```

Строка 171:
```text
Сегодня нет дня мероприятия.
```

Строка 175:
```text
⚪ Чекин закрыт: {html.escape(day.label)}. Волонтёры по-прежнему могут отмечать вручную.
```

Строка 185:
```text
включён
```

Строка 185:
```text
выключен
```

Строка 187:
```text
🖥 Экран чекина: {state}
Открой на ноутбуке у входа и разверни на весь экран (F11). Ссылки ниже — не публикуй их: с экраном QR можно отметиться из любой точки.

Экран: {_screen_url(settings)}
Дашборд: {_dashboard_url(settings)}
```

Строка 199:
```text
🖥 Открыть экран QR
```

Строка 201:
```text
📊 Дашборд
```

Строка 207:
```text
(нужны WEBHOOK_BASE_URL и SCREEN_SECRET)
```

Строка 213:
```text
(нужны WEBHOOK_BASE_URL и DASHBOARD_SECRET)
```

Строка 224:
```text
Дней мероприятия нет. /days
```

Строка 230:
```text
 … и ещё {len(items) - 40}
```

Строка 237:
```text
📊 <b>{html.escape(day.label)}</b>: отмечено <b>{s.checked}</b> из {s.total} ({pct}%)
```

Строка 238:
```text
Соло: {s.solo_checked}/{s.solo_total}
```

Строка 240:
```text
✅ Команды в полном составе
```

Строка 241:
```text
🟡 Частично
```

Строка 242:
```text
⚪ Никого
```

Строка 243:
```text

Дашборд: {_dashboard_url(settings)}
```

Строка 254:
```text
Подозрительных событий нет 👌
```

Строка 256:
```text
🚨 <b>Последние подозрительные события</b>
```

### app/bot/handlers/menu.py

Строка 87:
```text
🤔 Не понял это сообщение. Если делаешь рассылку, следуй подсказке выше. Админка: /admin
```

### app/bot/handlers/polls.py

Строка 120:
```text
🕒 Опрос уходит автоматически ({settings.attendance_poll_at}, один раз). Вручную запустить нельзя.
```

Строка 123:
```text
Опрос явки уже идёт. Сначала закрой его: <code>/poll close</code>
```

Строка 134:
```text
Формат: <code>/poll start 13.11 20:00 6 1</code> — дедлайн, через сколько часов напомнить, сколько раз.
```

Строка 142:
```text
до {deadline.astimezone(tz)}
```

Строка 142:
```text
без дедлайна
```

Строка 144:
```text
📋 Опрос #{poll.id} запущен ({dl}): сначала анонс #{b.id}, сразу за ним опрос, {b.stats.get('total', 0)} получателей.
Напоминание не ответившим и «Пока думаю»: через {hours} ч, раз: {reminders}.
```

Строка 151:
```text
Опроса явки ещё не было.
Запуск: <code>/poll start</code> или <code>/poll start 13.11 20:00 6 1</code> (дедлайн, через сколько часов напомнить, сколько раз).
```

Строка 159:
```text
Опрос #{poll.id} закрыт: ответы больше не принимаются.
```

Строка 166:
```text
📞 Список на обзвон (CSV)
```

Строка 166:
```text
👥 Отчёт по командам
```

Строка 189:
```text
📞 На обзвон: {len(rows)} человек (не открыли бота, не ответили, «Пока думаю»).
Результат звонка вноси в карточке участника: /find → «📞 Результат обзвона».
```

Строка 197:
```text
То же записано на лист «calls» в Google Sheet.
```

Строка 199:
```text
⚠️ В Google Sheet записать не вышло: {html.escape(str(exc))}
```

Строка 206:
```text
Опроса ещё не было
```

Строка 212:
```text

… и ещё {len(items) - 60}
```

Строка 217:
```text
✅ Все подтвердили
```

Строка 218:
```text
❌ Кто-то отказался
```

Строка 219:
```text
🙈 Никто не ответил
```

Строка 220:
```text
⏳ Частично
```

Строка 235:
```text
Опроса явки ещё не было
```

Строка 238:
```text
📞 Что ответил участник по телефону?
```

Строка 249:
```text
Не найдено
```

Строка 256:
```text
📞 Записал: {html.escape(participant.full_name)} — {html.escape(option.label_ru)} (по обзвону).
```

### app/bot/handlers/service.py

Строка 16:
```text
✅ уже указан в ADMIN_CHAT_ID
```

Строка 16:
```text
впиши его в ADMIN_CHAT_ID
```

Строка 17:
```text
ID этого чата: <code>{message.chat.id}</code>
{configured}
```

### app/bot/handlers/start.py

Строка 211:
```text
Привет! Ты в команде бота JARYQ 🛠
```

### app/main.py

Строка 167:
```text
Неверные или отсутствующие переменные окружения: {problems}
```

### app/services/broadcast.py

Строка 97:
```text
строка {n}: нужен формат «Текст | https://ссылка»
```

Строка 100:
```text
строка {n}: ссылка должна начинаться с https://
```

Строка 110:
```text
друг
```

Строка 176:
```text
Рассылку в статусе {b.status} нельзя запустить
```

Строка 314:
```text
Telegram 429 не отпускает
```

Строка 391:
```text

🧪 TEST_MODE: отправлено только админам.
```

Строка 394:
```text

Заняло: {int((b.finished_at - b.started_at).total_seconds())} с
```

Строка 396:
```text
📊 <b>Рассылка #{b.id} «{html.escape(b.title)}» завершена</b>
Получателей: {s.get('total', 0)}
✅ Отправлено: {s.get('sent', 0)}
🚫 Заблокировали бота: {s.get('blocked', 0)}
❌ Ошибки: {s.get('failed', 0)}{duration}{test}
```

### app/services/cards.py

Строка 22:
```text
Команда: {esc(participant_team_name(p))}
```

Строка 32:
```text
Состав:
```

Строка 33:
```text
Телефон: {esc(p.phone or p.phone_raw or '—')}
```

Строка 38:
```text
Вуз: {esc(p.university)}
```

Строка 43:
```text
Бот: ✅ {who} {linked}
```

Строка 45:
```text
⚠️ Заблокировал бота
```

Строка 47:
```text
Бот: ⏳ ещё не открывал
```

Строка 50:
```text
Опрос «Придёшь?»: {esc(answer) if answer else '—'}
```

Строка 51:
```text
Финал: 🏆 да
```

Строка 51:
```text
Финал: нет в списке
```

Строка 62:
```text
Чекин {esc(day.label)}: {mark}
```

### app/services/checkin.py

Строка 77:
```text
тест
```

Строка 324:
```text
Формат: 14.11 08:00-13:00 День 1
```

Строка 326:
```text
Конец окна должен быть позже начала
```

### app/services/exports.py

Строка 17:
```text
да
```

Строка 17:
```text
нет
```

Строка 19:
```text
волонтёр
```

Строка 19:
```text
админ
```

Строка 36:
```text
Чекин {day.label}
```

Строка 53:
```text
Статус бота (BOT)
```

Строка 64:
```text
ID заявки
```

Строка 64:
```text
Имя
```

Строка 64:
```text
Почта
```

Строка 64:
```text
Телефон
```

Строка 64:
```text
Telegram (форма)
```

Строка 64:
```text
Команда
```

Строка 64:
```text
Роль
```

Строка 64:
```text
Вуз
```

Строка 65:
```text
Открыл бота
```

Строка 65:
```text
Telegram в боте
```

Строка 65:
```text
Заблокировал бота
```

Строка 65:
```text
Придёт?
```

Строка 65:
```text
Причина
```

Строка 65:
```text
Финал
```

Строка 66:
```text
Чекин: {d.label}
```

Строка 75:
```text
 (обзвон)
```

Строка 107:
```text
Время
```

Строка 107:
```text
Имя
```

Строка 107:
```text
Команда
```

Строка 107:
```text
Телефон
```

Строка 107:
```text
Почта
```

Строка 107:
```text
Способ
```

Строка 107:
```text
Кто отметил (ID)
```

Строка 130:
```text
Финалисты · {label} (BOT)
```

Строка 130:
```text
Финалисты (BOT)
```

Строка 153:
```text
Команда
```

Строка 153:
```text
Имя
```

Строка 153:
```text
Телефон
```

Строка 153:
```text
Почта
```

Строка 153:
```text
Открыл бота
```

Строка 153:
```text
Пришёл
```

Строка 153:
```text
Время
```

Строка 153:
```text
Способ
```

Строка 153:
```text
Команда на месте
```

Строка 181:
```text
да, НЕ финалист
```

Строка 185:
```text
Список финалистов пуст: впишите почты финалистов во вкладку «Финал (BOT)»
```

Строка 191:
```text
Статус бота (BOT)
```

### app/services/importer.py

Строка 21:
```text
Имя
```

Строка 21:
```text
ФИО
```

Строка 22:
```text
Почта
```

Строка 23:
```text
Телефон
```

Строка 24:
```text
Телеграм
```

Строка 26:
```text
Университет
```

Строка 27:
```text
Курс
```

Строка 28:
```text
Специальность
```

Строка 32:
```text
Роль в команде
```

Строка 33:
```text
ID заявки
```

Строка 35:
```text
Состояние
```

Строка 35:
```text
Статус
```

Строка 35:
```text
Отбор
```

Строка 36:
```text
Команда
```

Строка 54:
```text
соло
```

Строка 98:
```text
соло
```

Строка 103:
```text
ищ
```

Строка 151:
```text
ё
```

Строка 151:
```text
е
```

Строка 171:
```text
… остальные ошибки не показаны
```

Строка 215:
```text
Нет колонки с email («Email» или «Почта»). Нашёл колонки: {found}.
```

Строка 217:
```text
В таблице нет колонки с именем («Full name» или «Имя»). Проверь SHEET_COLUMN_MAP.
```

Строка 221:
```text
В таблице нет колонки отбора («{selected_column}» или «Состояние»). Добавь её или импортируй кнопкой «Импортировать всех из файла», если в файле только отобранные.
```

Строка 236:
```text
строка {line_no}: нет корректного email
```

Строка 254:
```text
строка {line_no} ({email}): пустое имя
```

Строка 260:
```text
строка {line_no} ({email}): не разобрал телефон «{phone_raw}»
```

Строка 308:
```text
строка {line_no} ({email}): «{ptype}», но Team name пустой
```

Строка 330:
```text
команда
```

Строка 331:
```text
почта
```

Строка 333:
```text
Нужны колонки team_name и email.
```

Строка 343:
```text
строка {line_no}: нужны и email, и команда
```

Строка 370:
```text
почта
```

Строка 372:
```text
Нужна колонка с почтой («Почта» или «Email»).
```

### app/services/polls.py

Строка 34:
```text
🟢 Приду
```

Строка 35:
```text
🔴 Не смогу
```

Строка 36:
```text
🟡 Пока думаю
```

Строка 41:
```text
⏳ <b>JARYQ уже совсем скоро!</b>

📍 <b>Venue:</b> Nazarbayev University
🗓 <b>Date:</b> 29–31 января

<b>Ты придёшь?</b>
```

Строка 70:
```text
🎮 <b>Не упусти шанс выиграть 5 000 000 тенге на JARYQ!</b>

Три дня кейс-чемпионата вместе с командой. И это не только код и дедлайны. AIESEC позаботились о том, чтобы твой опыт был незабываемым!

☕️ кофе-брейки, чтобы перезарядиться и обсудить идеи
🏓 коворкинг-зоны для спокойной работы
📸 фотобудка и геймификация, чтобы осталась память о хакатоне
🎁 мерчпак на память
🤝 нетворкинг и знакомства, из которых может вырасти что-то большее

За эти три дня ты поработаешь над реальным кейсом, найдёшь своих людей и попадёшь в комьюнити, которое не заканчивается вместе с хакатоном.

📍 Nazarbayev University
🗓 29–31 января
```

Строка 131:
```text
Опрос #{poll.id}
```

Строка 141:
```text
Анонс перед опросом #{poll.id}
```

Строка 237:
```text
Напоминание по опросу #{poll.id}
```

Строка 238:
```text
⏰ <b>Напоминание</b>
```

Строка 276:
```text
не открыл бота
```

Строка 278:
```text
не ответил на опрос
```

Строка 280:
```text
ответил «Пока думаю»
```

Строка 332:
```text
📋 <b>Опрос #{poll.id}</b> · {'идёт' if is_open(poll) else 'закрыт'}
```

Строка 332:
```text
идёт
```

Строка 332:
```text
закрыт
```

Строка 335:
```text
Не ответили: {max((linked or 0) - len(answers), 0)} из {linked} в боте
```

Строка 336:
```text
Не открыли бота: {(total or 0) - (linked or 0)}
```

Строка 338:
```text
Из них внесено по обзвону: {calls}
```

Строка 339:
```text
Напоминаний отправлено: {poll.reminders_sent}/{poll.max_reminders}
```

### app/services/security.py

Строка 25:
```text
Попытка привязать чужую заявку
```

Строка 26:
```text
Аккаунт уже привязан к другому участнику
```

Строка 27:
```text
Прислан чужой контакт
```

Строка 28:
```text
Один номер у нескольких участников
```

Строка 29:
```text
Много попыток с неверными ссылками
```

Строка 30:
```text
Много попыток чекина с неверным QR
```

Строка 31:
```text
🙋 Нужна помощь на входе
```

Строка 54:
```text
без username
```

### app/services/segments.py

Строка 29:
```text
ответили «Приду»
```

Строка 29:
```text
ответили «Не смогу»
```

Строка 29:
```text
ответили «Пока думаю»
```

Строка 29:
```text
не ответили на опрос
```

Строка 98:
```text
Неизвестный сегмент: {kind}
```

Строка 115:
```text
все привязанные участники
```

Строка 119:
```text
не ответили на опрос или ещё не решили
```

Строка 121:
```text
отмечены в {day_label}
```

Строка 123:
```text
не отмечены в {day_label}
```

Строка 125:
```text
ответили «Приду», но не отмечены в {day_label}
```

Строка 128:
```text
команда «{team.name if team else '?'}»
```

Строка 130:
```text
без команды (Solo и Looking For Team)
```

Строка 132:
```text
тест: только мне
```

Строка 134:
```text
кастом: {len(spec.get('participant_ids') or [])} чел. по списку
```

Строка 136:
```text
финалисты
```

Строка 138:
```text
финалисты, не отмеченные в {day_label}
```

### app/services/sheet_sync.py

Строка 47:
```text
Лист «{client.last_read_title}» в Google-таблице пустой. Положите туда прошедших отбор (строки в том же формате, что и у кандидатов).
```

Строка 60:
```text
Лист «{client.last_read_title}»: {exc}
```

Строка 79:
```text
Лист «{name}»: {exc}
```

Строка 122:
```text
📥 <b>Импорт завершён</b>
```

Строка 123:
```text
Строк в источнике: {report.rows}
```

Строка 124:
```text
Новых участников: {report.created}
```

Строка 125:
```text
Обновлено: {report.updated}, без изменений: {report.unchanged}
```

Строка 126:
```text
Не отобраны (пропущены): {report.not_selected}
```

Строка 129:
```text
Повторных заявок (взята последняя): {report.duplicates}
```

Строка 131:
```text
⚠️ Сняты с отбора: {report.deselected} (бот перестанет их пускать)
```

Строка 134:
```text
🛑 Из списка пропало сразу {report.deselect_blocked} человек — похоже на ошибку, доступ НЕ закрыт. Если это намеренно, уберите их частями или импортируйте файлом.
```

Строка 138:
```text
Новых команд: {report.teams_created}
```

Строка 140:
```text

❌ <b>Ошибки</b> (строки пропущены):
```

Строка 143:
```text

… и ещё {len(report.warnings) - 10}
```

Строка 144:
```text

⚠️ <b>Предупреждения</b>:
```

Строка 150:
```text
👥 <b>Команды назначены</b>
```

Строка 151:
```text
Строк: {report.rows}, назначено: {report.assigned}, без изменений: {report.unchanged}
```

Строка 152:
```text
Новых команд: {report.teams_created}
```

Строка 156:
```text
 и ещё {len(report.unknown_emails) - 15}
```

Строка 157:
```text
⚠️ Нет среди участников: {sample}{more}
```

Строка 159:
```text
❌ Ошибки:
```

### app/services/sources.py

Строка 44:
```text
Не удалось прочитать файл: сохраните CSV в кодировке UTF-8
```

Строка 67:
```text
Не удалось открыть Excel-файл: {exc}
```

Строка 126:
```text
Google Sheets не настроен: нужны SHEET_ID и GOOGLE_SERVICE_ACCOUNT_JSON
```

Строка 157:
```text
Google Sheets: не удалось {what}: {exc}
```

Строка 160:
```text
кандидаты
```

Строка 160:
```text
заявки
```

Строка 161:
```text
прошли отбор (bot)
```

Строка 161:
```text
прошли отбор
```

Строка 161:
```text
прошедшие
```

Строка 161:
```text
отобранные
```

Строка 161:
```text
прошедшие отбор
```

Строка 164:
```text
Состояние
```

Строка 164:
```text
Имя
```

Строка 164:
```text
Почта
```

Строка 164:
```text
Метка
```

Строка 165:
```text
Вложения
```

Строка 166:
```text
Нужно внимание
```

Строка 166:
```text
Создано
```

Строка 166:
```text
ID заявки
```

Строка 184:
```text
В Google-таблице нет вкладки «{name}». Есть: {titles}. Создайте её и перенесите туда прошедших.
```

Строка 188:
```text
статус бота
```

Строка 191:
```text
чекин
```

Строка 211:
```text
прочитать лист «{worksheet or 'первый'}»
```

Строка 211:
```text
первый
```

Строка 224:
```text
создать лист «{name}»
```

Строка 227:
```text
прочитать список вкладок
```

Строка 236:
```text
Чекин
```

Строка 242:
```text
удалить вкладки прошлых дней
```

Строка 270:
```text
записать лист «{worksheet}»
```

### app/workers/jobs.py

Строка 23:
```text
📄 <b>Google-таблица</b>
{html.escape(text)}
```

Строка 33:
```text
Не получилось обновить вкладки бота: {exc}
```

Строка 46:
```text
Автоимпорт ждёт: {exc}
```

Строка 53:
```text
📥 Автоимпорт: новых {report.created}, снято с отбора {report.deselected}, ошибок {len(report.errors)}.
```

Строка 60:
```text
🛑 Во вкладке «{ctx.settings.sheet_applications_worksheet}» пропало сразу {report.deselect_blocked} человек. Доступ им НЕ закрыт — проверьте, не очистили ли вкладку случайно.
```

Строка 74:
```text
Финалисты не обновились: {exc}
```

Строка 83:
```text
Сегодня финал, а вкладка «{ctx.settings.sheet_finalists_worksheet}» пустая. Пока она пустая, QR отмечает всех подряд. Впишите туда почты финалистов.
```

Строка 89:
```text
Во вкладке «{ctx.settings.sheet_finalists_worksheet}» есть почты, которых нет среди участников:
```

Строка 130:
```text
⚠️ Событие {event.type} для бота игр не доставлено за сутки (попыток: {event.attempts}). Последняя ошибка: {event.last_error}
```

## 3. Веб-страницы (экран QR, дашборд, сканер)

### checkin_screen.html
```text
<title>JARYQ · Чекин</title>
<span class="chip day" id="day">Чекин</span>
<span class="chip">📅 29–31 января</span>
<p class="scan">Отметься<br><span class="accent">через бота в Telegram</span></p>
<li><span>Открой бота <span class="bot" id="bot">участника в Telegram</span></span></li>
<li><span>Нажми внизу <span class="btn">✅ Отметиться</span></span></li>
<li><span>Наведи сканер на этот QR</span></li>
<div class="closed"><div><b>Загрузка…</b></div></div>
el("day").textContent = s.day ? s.day : "Чекин";
closed: ["Чекин закрыт", "Подойди к регистрационной стойке"],
screen_off: ["Экран на паузе", "Подойди к регистрационной стойке"],
misconfigured: ["Нет настроек", "Нужны CHECKIN_SECRET и имя бота"],
}[s.state] || ["Чекин закрыт", ""];
<div class="t"><span>Новый код через</span><span id="timer"></span></div></div>`;
timer.textContent = `${left} с`;
el("error").textContent = "Нет связи с сервером, пробую снова…";
```

### dashboard.html
```text
<title>JARYQ · Дашборд</title>
<h1>JARYQ · Чекин</h1>
<div class="tile"><div class="v" id="checked">—</div><div class="l">отмечено</div></div>
<div class="tile"><div class="v" id="pct">—</div><div class="l">от отобранных</div></div>
<div class="tile"><div class="v" id="full">—</div><div class="l">команд в полном составе</div></div>
<div class="tile"><div class="v" id="partial">—</div><div class="l">команд частично</div></div>
<div class="tile"><div class="v" id="none">—</div><div class="l">команд — никого</div></div>
<div class="tile"><div class="v" id="linked">—</div><div class="l">привязали бота</div></div>
<div class="card"><h2>Чекины по времени (10 мин)</h2><canvas id="chart"></canvas></div>
<div class="card"><h2>Последние отметки</h2><table id="recent"></table></div>
<h2>Команды <input id="q" placeholder="Поиск по команде или имени" style="margin-left:8px; width:min(320px,100%)"></h2>
$("teams").innerHTML = "<tr><th>Команда</th><th>На месте</th><th>Состав</th></tr>" + rows.map((t) =>
$("updated").textContent = `обновлено ${data.generated_at}`;
`<option value="${d.id}" ${data.day && d.id === data.day.id ? "selected" : ""}>${esc(d.label)}${d.open ? " · открыт" : ""}</option>`).join("");
"<tr><td class='muted'>Пока никого</td></tr>";
$("updated").textContent = "нет связи с сервером…";
```

### webapp_scan.html
```text
<title>Чекин</title>
<h1>✅ Чекин JARYQ</h1>
<p id="msg">Наведи камеру на QR на экране у входа.</p>
<button id="scan" hidden>📷 Сканировать QR</button>
tg.showScanQrPopup({ text: "Наведи камеру на QR на экране у входа" }, (text) => {
msg.textContent = "Это не QR чекина. Отсканируй QR на экране у входа.";
msg.innerHTML = "Сканер в этом приложении недоступен.<br>Открой камеру телефона и наведи её на QR на экране — Telegram откроет бота и отметит тебя.";
```

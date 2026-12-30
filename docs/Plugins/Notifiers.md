---
title: Notifiers
---

# Notifier plugins

Notifications can be delivered by many different services. In order to allow any notification service to be used for any type of notification, we have split apart the plugins that generate messages from the plugins that deliver the messages. 

## Configuring your messages

The [notify](notify.md) plugin is used to configure what notifications should be sent for a given task. In the future there may be other FlexGet subsystems which can also send notifications using these plugins.

## Notifiers

These plugins are responsible for delivering notifications. One or more of them can be chosen in the `via` configuration option of the [notify](notify.md) plugin.

| **Keyword** | **Description** |
| --- | --- |
| [email](Notifiers/email.md) | Send an email message |
| [gotify](Notifiers/gotify.md) | Send a [Gotify](https://gotify.net) notification |
| [join](Notifiers/join.md) | Send a [Join](https://joaoapps.com/join/) notification |
| [notifymyandroid](Notifiers/notifymyandroid.md) | Send a [NMA](http://www.notifymyandroid.com/) notification |
| [mqtt](Notifiers/mqtt.md) | Send MQTT notification |
| [matrix](Notifiers/matrix.md) | Send [matrix](https://matrix.org) notification |
| [prowl](Notifiers/prowl.md) | Send a [Prowl](https://www.prowlapp.com/) notification |
| [pushalot](Notifiers/pushalot.md) | Send a [Pushalot](https://pushalot.com/) notification |
| [pushbullet](Notifiers/pushbullet.md) | Send a [Pushbullet](https://www.pushbullet.com/) notification |
| [pushover](Notifiers/pushover.md) | Send a [Pushover](https://pushover.net/apps/clone/Flexget) notification |
| [pushsafer](Notifiers/pushsafer.md) | Send a [Pushsafer](https://www.pushsafer.com/en/FlexGet) notification |
| [rapidpush](Notifiers/rapidpush.md) | Send a [Rapidpush](https://rapidpush.net/) notification |
|[discord](Notifiers/discord.md) | Send a [Discord](https://discordapp.com/) notification
| [slack](Notifiers/slack.md) | Send a [Slack](https://slack.com/) notification |
| [sms_ru](Notifiers/sms_ru.md) | Send a [SMS.RU](http://sms.ru/) notification |
| [telegram](Notifiers/telegram.md) | Send a [Telegram](https://telegram.org/) notification |
| [xmpp](Notifiers/xmpp.md) | Send an [XMPP](https://xmpp.org/) notification |
| [ms_teams](Notifiers/ms_teams.md) |Send a [Microsoft Teams](https://products.office.com/en-us/microsoft-teams/group-chat-software) notification |

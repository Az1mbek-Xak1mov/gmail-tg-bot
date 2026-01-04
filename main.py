import asyncio
import logging

from aiogram import Bot
from aiogram.client.default import DefaultBotProperties

import config
import format_mail
import receive_mail

bot = Bot(token=config.TOKEN,default=DefaultBotProperties(parse_mode='HTML'))


async def check_mail(username, password):
    try:
        conn = receive_mail.get_conn(username, password)
        for msg_id, email_msg in receive_mail.receive_mail(conn):
            formatted_text = format_mail.mail_to_text(email_msg)
            print(f"Sending email ID: {msg_id}")
            await bot.send_message(config.TG_RECEIVER, formatted_text)
        else:
            logging.info(f"No new messages in {username} mailbox")
    except Exception as ex:
        try:
            logging.exception("check_mails")
            await bot.send_message(config.TG_RECEIVER, f"{username} exception: \n{str(ex)}")
        except:
            logging.exception(f"Failed to send message to user {config.TG_RECEIVER}")
        return


async def check_daemon(timeout):
    while True:
        try:
            for username, password in config.MAIL_BOXES:
                await check_mail(username, password)
        except Exception as ex:
            logging.exception("check_daemon")
        await asyncio.sleep(timeout)


if __name__ == '__main__':
    asyncio.run(check_daemon(config.UPDATE_INTERVAL))



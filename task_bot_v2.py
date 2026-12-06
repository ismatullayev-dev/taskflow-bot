import os
from task_storage import TaskStore
from task_service import Tasks
from task_handlers import reply

def main():
    from telegram.ext import Application, MessageHandler, filters
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise RuntimeError("Set BOT_TOKEN")
    service = Tasks(TaskStore(os.environ.get("TASK_DB","taskflow_v2.db")))
    async def handle(update, context):
        message = update.effective_message
        if message and update.effective_user and message.text:
            result = reply(service,update.effective_user.id,message.text)
            for start in range(0,len(result),4000):
                await message.reply_text(result[start:start+4000])
    app = Application.builder().token(token).build()
    app.add_handler(MessageHandler(filters.TEXT & filters.ChatType.PRIVATE,handle))
    app.run_polling()

if __name__ == "__main__":
    main()

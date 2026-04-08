import asyncio
from telegram import Bot
from telegram.ext import Application, MessageHandler, filters 

# ===== CONFIGURATION - EDIT THESE VALUES =====
BOT_TOKEN = "7832715145:AAFK6DC0jF6cErBLx-4-7axjqtsOdENYcxg"           # From @BotFather
GROUP_ID =  -1001988786052                # Your group ID (with minus sign)
CHANNEL_ID = -1003787269185                 # Your channel ID (with minus sign)
# ============================================ 

async def handle_video(update, context):
    """When user sends a video, forward it to both group and channel"""
    
    # Check if the message contains a video
    if update.message.video:
        video = update.message.video
        user = update.message.from_user.first_name
        
        print(f"📹 Received video from {user}: {video.file_name if video.file_name else 'No filename'}")
        
        # Send to GROUP
        try:
            await context.bot.send_video(
                chat_id=GROUP_ID,
                video=video.file_id,
                supports_streaming=True
            )
            print(f"✅ Forwarded to group: {GROUP_ID}")
        except Exception as e:
            print(f"❌ Failed to send to group: {e}")
        
        # Send to CHANNEL
        try:
            await context.bot.send_video(
                chat_id=CHANNEL_ID,
                video=video.file_id,
                supports_streaming=True
            )
            print(f"✅ Forwarded to channel: {CHANNEL_ID}")
        except Exception as e:
            print(f"❌ Failed to send to channel: {e}")
        
        # Confirm to user
        await update.message.reply_text("✅ Video forwarded to both group and channel!")
    
    # Optional: Also handle video notes (circle videos)
    elif update.message.video_note:
        video_note = update.message.video_note
        user = update.message.from_user.first_name
        
        print(f"🎥 Received video note from {user}")
        
        # Forward video note to both destinations
        for dest_id, dest_name in [(GROUP_ID, "group"), (CHANNEL_ID, "channel")]:
            try:
                await context.bot.send_video_note(
                    chat_id=dest_id,
                    video_note=video_note.file_id
                )
                print(f"✅ Video note sent to {dest_name}")
            except Exception as e:
                print(f"❌ Failed to send to {dest_name}: {e}")
        
        await update.message.reply_text("✅ Video note forwarded to both group and channel!") 

async def main():
    # Create the bot application
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Add handler for videos and video notes
    app.add_handler(MessageHandler(filters.VIDEO | filters.VIDEO_NOTE, handle_video))
    
    # Also respond to /start command
    async def start(update, context):
        await update.message.reply_text(
            "🎬 **Video Forwarder Bot Active**\n\n"
            "Send me any video, and I'll forward it to:\n"
            "✅ Your Group\n"
            "✅ Your Channel\n\n"
            "Just send a video to get started!",
            parse_mode="Markdown"
        )
    
    from telegram.ext import CommandHandler
    app.add_handler(CommandHandler("start", start))
    
    print("🤖 Bot is running... Send videos to test!")
    print(f"📤 Will forward to Group ID: {GROUP_ID}")
    print(f"📤 Will forward to Channel ID: {CHANNEL_ID}")
    
    # Start polling for messages
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    
    # Keep running
    await asyncio.Event().wait() 

if __name__ == "__main__":
    asyncio.run(main())

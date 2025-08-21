import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext, CallbackQueryHandler

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)
logger = logging.getLogger(__name__)

# Bot token from environment variable (set this in render.com dashboard)
TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')

# Your channel and Twitter details
CHANNEL_USERNAME = "@your_channel_username"  # Replace with your channel username
TWITTER_USERNAME = "@your_twitter_username"  # Replace with your Twitter username

async def start(update: Update, context: CallbackContext) -> None:
    """Send message on /start"""
    user = update.effective_user
    welcome_message = (
        f"Hello {user.first_name}! 👋\n\n"
        "Welcome to the DariayeBot Airdrop Program!\n\n"
        "To qualify for the airdrop, you need to complete the following tasks:\n\n"
        "1. Join our Telegram channel\n"
        "2. Follow our Twitter account\n"
        "3. Submit your Solana wallet address\n\n"
        "Complete all tasks and get rewarded!"
    )
    
    # Create inline keyboard with buttons for tasks
    keyboard = [
        [InlineKeyboardButton("Join Channel", url=f"https://t.me/{CHANNEL_USERNAME[1:]}")],
        [InlineKeyboardButton("Follow Twitter", url=f"https://twitter.com/{TWITTER_USERNAME[1:]}")],
        [InlineKeyboardButton("I've Completed All Tasks", callback_data="completed_tasks")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(welcome_message, reply_markup=reply_markup)

async def button_handler(update: Update, context: CallbackContext) -> None:
    """Handle button callbacks"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "completed_tasks":
        message = (
            "Great! 🎉\n\n"
            "Now please send your Solana wallet address to complete the process.\n\n"
            "Example: 7a45S8K1e3n2G7bH0c9Fd2J8k3L5m6P0q9R2t4X6y8U1w3Z7v"
        )
        await query.edit_message_text(text=message)

async def handle_wallet_address(update: Update, context: CallbackContext) -> None:
    """Handle wallet address submission"""
    wallet_address = update.message.text.strip()
    
    # Simple validation for Solana wallet address (basic length check)
    if len(wallet_address) < 32 or len(wallet_address) > 44:
        await update.message.reply_text(
            "This doesn't look like a valid Solana wallet address. "
            "Please check and try again.\n\n"
            "Example: 7a45S8K1e3n2G7bH0c9Fd2J8k3L5m6P0q9R2t4X6y8U1w3Z7v"
        )
        return
    
    # Success message
    success_message = (
        "🎉 Congratulations! 🎉\n\n"
        "You have successfully qualified for the DariayeBot Airdrop!\n\n"
        "Well-done, hope you didn't cheat the system.\n\n"
        f"10 SOL is on its way to your address: {wallet_address}\n\n"
        "Note: This is a test bot. No actual SOL will be sent."
    )
    
    await update.message.reply_text(success_message)

async def help_command(update: Update, context: CallbackContext) -> None:
    """Send a message when the command /help is issued."""
    help_text = (
        "🤖 DariayeBot Airdrop Instructions:\n\n"
        "/start - Begin the airdrop qualification process\n"
        "/help - Show this help message\n\n"
        "Complete all tasks and submit your Solana wallet address to qualify for the airdrop!"
    )
    await update.message.reply_text(help_text)

def main() -> None:
    """Start the bot."""
    # Create the Application
    application = Application.builder().token(TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_wallet_address))

    # Start the Bot
    application.run_polling()

if __name__ == '__main__':
    main()

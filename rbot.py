import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# ============================================
# CONFIGURATION
# ============================================

TOKEN = "8738395399:AAFPm-f7LhaxetUILScJEee0D3wy6REcf0I"
MINI_APP_URL = "https://brutecrypto-1c0.caffeine.xyz/"

# URLs and contacts
COMMUNITY_URL = "https://t.me/brutecryptotm"
SUPPORT_CONTACT = "https://t.me/brutecryptoadm"
BUY_KEY_CONTACT = "https://t.me/brutecryptoadm"

# Enable logging
logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================
# COMMAND HANDLERS
# ============================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send welcome message with main menu buttons in grid layout"""
    
    # Grid layout: 2 buttons per row
    keyboard = [
        [InlineKeyboardButton("🚀 Launch Brute Crypto", web_app=WebAppInfo(url=MINI_APP_URL))],
        [
            InlineKeyboardButton("👥 Community", url=COMMUNITY_URL),
            InlineKeyboardButton("📖 How it works", callback_data="how_it_works")
        ],
        [
            InlineKeyboardButton("🔑 Buy Key", url=BUY_KEY_CONTACT),
            InlineKeyboardButton("🛟 Support", url=SUPPORT_CONTACT)
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    message = (
        "⚡ **Brute Crypto** — your shortcut to forgotten crypto funds.\n\n"
        "Scan, find, and recover lost wallets across multiple blockchains — directly inside Telegram.\n\n"
        "✅ No installation required\n"
        "✅ Dedicated servers per user\n"
        "✅ Real-time dashboard\n\n"
        "**Choose an option below:**"
    )
    
    await update.message.reply_text(message, reply_markup=reply_markup, parse_mode="Markdown")


async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle button callbacks"""
    
    query = update.callback_query
    await query.answer()
    
    if query.data == "how_it_works":
        message = (
            "📖 **How Brute Crypto Works**\n\n"
            "Everything runs on high-performance servers — no installation required. "
            "The system continuously generates mnemonic phrases and verifies them across "
            "multiple blockchains (BTC, ETH, BNB, TRON, SOL, LTC and others) to detect active balances.\n\n"
            "When a wallet with funds is found, all details instantly appear in your personal dashboard, "
            "where you can track progress and results in real time.\n\n"
            "🔒 Each user operates on a dedicated server, ensuring privacy, stability and full data protection.\n\n"
            "⚡ Launch your scan and watch results appear live."
        )
        await query.edit_message_text(message, parse_mode="Markdown")
        await query.edit_message_reply_markup(None)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send help message"""
    
    keyboard = [
        [
            InlineKeyboardButton("🚀 Launch", web_app=WebAppInfo(url=MINI_APP_URL)),
            InlineKeyboardButton("👥 Community", url=COMMUNITY_URL)
        ],
        [
            InlineKeyboardButton("📖 How it works", callback_data="how_it_works"),
            InlineKeyboardButton("🔑 Buy Key", url=BUY_KEY_CONTACT)
        ],
        [
            InlineKeyboardButton("🛟 Support", url=SUPPORT_CONTACT)
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    message = (
        "🆘 **Help Center**\n\n"
        "**Commands:**\n"
        "/start — Main menu\n"
        "/help — This message\n"
        "/scan — Start a new scan\n"
        "/status — Check scan progress\n"
        "/wallet — View found wallets\n\n"
        "**Need Support?**\n"
        "Contact: @brutecryptoadm\n\n"
        "**Buy Key:**\n"
        "@brutecryptoadm"
    )
    await update.message.reply_text(message, reply_markup=reply_markup, parse_mode="Markdown")


async def scan_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Quick scan command"""
    
    keyboard = [[InlineKeyboardButton("🚀 Launch Brute Crypto", web_app=WebAppInfo(url=MINI_APP_URL))]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    message = (
        "🔍 **Start a New Scan**\n\n"
        "Click the button below to open Brute Crypto dashboard and begin scanning.\n\n"
        "Select your blockchains and watch results appear in real-time!"
    )
    await update.message.reply_text(message, reply_markup=reply_markup, parse_mode="Markdown")


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Check scan status (demo)"""
    
    message = (
        "📊 **Current Scan Status**\n\n"
        "Active scans: 1\n"
        "Keys generated: 12,847\n"
        "Wallets found: 3\n"
        "Progress: 43%\n\n"
        "Open the Mini App for detailed live updates!"
    )
    await update.message.reply_text(message, parse_mode="Markdown")


async def wallet_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show found wallets (demo)"""
    
    message = (
        "💰 **Found Wallets**\n\n"
        "| Blockchain | Address | Balance |\n"
        "|------------|---------|---------|\n"
        "| Bitcoin | 1A1zP1eP5QG... | 0.002 BTC |\n"
        "| Ethereum | 0x742d35Cc66... | 1.5 ETH |\n"
        "| TRON | TZ4UXx... | 500 TRX |\n\n"
        "Open the Mini App for full details and export options!"
    )
    await update.message.reply_text(message, parse_mode="Markdown")


# ============================================
# MAIN FUNCTION
# ============================================

def main():
    """Start the bot"""
    
    app = Application.builder().token(TOKEN).build()
    
    # Command handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("scan", scan_command))
    app.add_handler(CommandHandler("status", status_command))
    app.add_handler(CommandHandler("wallet", wallet_command))
    
    # Callback handler
    app.add_handler(CallbackQueryHandler(handle_callback))
    
    # Start bot
    print("🤖 Brute Crypto Bot is running...")
    print(f"Bot Token: {TOKEN[:20]}...")
    print(f"Mini App URL: {MINI_APP_URL}")
    app.run_polling()


if __name__ == "__main__":
    main()
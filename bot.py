import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "8641753744:AAGpySFSd9CmvM2SWuLf6TP7xiMw8FscRPw"

bot = telebot.TeleBot(TOKEN)

# Temporary memory to store user choices
user_data = {}

# 1. /start Command -> Category Choice
@bot.message_handler(commands=['start'])
def send_welcome(message):
    chat_id = message.chat.id
    user_data[chat_id] = {}  # Clear previous session data
    
    markup = InlineKeyboardMarkup(row_width=2)
    markup.add(
        InlineKeyboardButton("👤 Real Life", callback_data="cat_real"),
        InlineKeyboardButton("🎭 Anime / Fiction", callback_data="cat_anime")
    )
    bot.send_message(chat_id, "Welcome! Choose your category to begin:", reply_markup=markup)

# Callback Handler for Button Clicks
@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    chat_id = call.message.chat.id
    data = call.data

    # 2. Pick Category -> Show Characters
    if data.startswith("cat_"):
        category = "Real Life" if data == "cat_real" else "Anime"
        user_data[chat_id]['category'] = category
        
        markup = InlineKeyboardMarkup(row_width=2)
        if category == "Real Life":
            markup.add(
                InlineKeyboardButton("👩 Your Mom", callback_data="char_Mom"),
                InlineKeyboardButton("👱‍♀️ Your Sister", callback_data="char_Sister"),
                InlineKeyboardButton("💅 Gay Best Friend", callback_data="char_Gay Friend"),
                InlineKeyboardButton("🌸 Gentle Friend", callback_data="char_Gentle Friend"),
                InlineKeyboardButton("💅 Trans Friend", callback_data="char_Trans Friend"),
                InlineKeyboardButton("🎀 Femboy Friend", callback_data="char_Femboy Friend")
            )
        else:
            markup.add(
                InlineKeyboardButton("🌸 Gentle Sister", callback_data="char_Gentle Sister"),
                InlineKeyboardButton("⚡ Tsundere Friend", callback_data="char_Tsundere"),
                InlineKeyboardButton("🎀 Femboy Friend", callback_data="char_Femboy"),
                InlineKeyboardButton("💅 Trans Bestie", callback_data="char_Trans Bestie"),
                InlineKeyboardButton("👑 Classmate", callback_data="char_Classmate"),
                InlineKeyboardButton("🖤 Goth Roommate", callback_data="char_Goth Roommate")
            )
        bot.edit_message_text(
            f"Selected: **{category}**.\nNow choose your character:", 
            chat_id, 
            call.message.message_id, 
            reply_markup=markup, 
            parse_mode="Markdown"
        )

    # 3. Pick Character -> Show Scenarios
    elif data.startswith("char_"):
        character = data.replace("char_", "")
        user_data[chat_id]['character'] = character
        
        markup = InlineKeyboardMarkup(row_width=2)
        markup.add(
            InlineKeyboardButton("💬 Flirty", callback_data="scen_Flirty"),
            InlineKeyboardButton("⚡ Comparing", callback_data="scen_Comparing"),
            InlineKeyboardButton("🤫 Secret / Taboo", callback_data="scen_Secret")
        )
        bot.edit_message_text(
            f"Character: **{character}**.\nSelect the scenario vibe:", 
            chat_id, 
            call.message.message_id, 
            reply_markup=markup, 
            parse_mode="Markdown"
        )

    # 4. Pick Scenario -> Show Role (Top/Bottom)
    elif data.startswith("scen_"):
        scenario = data.replace("scen_", "")
        user_data[chat_id]['scenario'] = scenario
        
        markup = InlineKeyboardMarkup(row_width=3)
        markup.add(
            InlineKeyboardButton("🔝 Top", callback_data="role_Top"),
            InlineKeyboardButton("🔄 Switch", callback_data="role_Switch"),
            InlineKeyboardButton("🔚 Bottom", callback_data="role_Bottom")
        )
        bot.edit_message_text(
            f"Scenario: **{scenario}**.\nFinally, select your role preference:", 
            chat_id, 
            call.message.message_id, 
            reply_markup=markup, 
            parse_mode="Markdown"
        )

    # 5. Final Output Setup
    elif data.startswith("role_"):
        role = data.replace("role_", "")
        user_data[chat_id]['role'] = role
        
        choices = user_data[chat_id]
        final_text = (
            f"✅ **Setup Complete!**\n\n"
            f"• **Category:** {choices.get('category')}\n"
            f"• **Character:** {choices.get('character')}\n"
            f"• **Scenario:** {choices.get('scenario')}\n"
            f"• **Your Role:** {choices.get('role')}\n\n"
            f"Ready to start!"
        )
        bot.edit_message_text(
            final_text, 
            chat_id, 
            call.message.message_id, 
            parse_mode="Markdown"
        )

# Run the bot continuously
bot.infinity_polling()

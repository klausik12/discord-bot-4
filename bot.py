import discord
from discord.ext import commands, tasks

TOKEN = "MTQwNDU3MzAwNzA2NTkwNzM4MQ.GcQII3.31Q2EZcV7VkAJvGfuIXToXgz5LBYulWDEXpFsY"
CHANNEL_ID = 1303774086207508531  # ID канала для сообщений
ROLE_ID = 1388500561728507905     # ID роли для упоминания

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.messages = True
intents.reactions = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ {bot.user} is online!")
    if not send_reminder.is_running():
        send_reminder.start()

@tasks.loop(minutes=20)
async def send_reminder():
    channel = bot.get_channel(CHANNEL_ID)
    if not channel:
        print("❌ Channel not found!")
        return

    role = channel.guild.get_role(ROLE_ID)
    if not role:
        print("❌ Role not found!")
        return

    text = (
        f">>> # ✅ FRIENDLY MATCH REMINDER\n"
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        f"**✅ React to join the match!**\n\n"
        f"## DETAILS\n"
        f"**📅 Date:** Today\n"
        f"**⏰ Time:** As soon as 7 players join\n"
        f"**👥 Players needed:** 7\n\n  "
        f"{role.mention}"
    )

    try:
        message = await channel.send(text)
        await message.add_reaction("✅")
        print("✅ Reminder sent successfully.")
    except discord.Forbidden:
        print("❌ Missing permissions to send messages or add reactions.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

bot.run(TOKEN)
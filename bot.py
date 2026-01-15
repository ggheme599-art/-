import discord
from discord.ext import commands
from discord import app_commands

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# "מסד נתונים" זמני
users = {}

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"Bot is ready as {bot.user}")

# /create
@bot.tree.command(name="create", description="פתיחת משתמש חדש")
@app_commands.describe(
    username="שם משתמש",
    password="סיסמה",
    email="אימייל"
)
async def create(interaction: discord.Interaction, username: str, password: str, email: str):
    user_id = interaction.user.id

    if user_id in users:
        await interaction.response.send_message(
            "❌ כבר יש לך משתמש.", ephemeral=True
        )
        return

    users[user_id] = {
        "username": username,
        "password": password,
        "email": email
    }

    await interaction.response.send_message(
        f"✅ המשתמש **{username}** נוצר בהצלחה!",
        ephemeral=True
    )

# /details
@bot.tree.command(name="details", description="צפייה בפרטי החשבון")
async def details(interaction: discord.Interaction):
    user_id = interaction.user.id

    if user_id not in users:
        await interaction.response.send_message(
            "❌ אין לך משתמש.", ephemeral=True
        )
        return

    user = users[user_id]
    await interaction.response.send_message(
        f"👤 **פרטי חשבון**\n"
        f"🧑 שם משתמש: {user['username']}\n"
        f"📧 אימייל: {user['email']}\n"
        f"🔑 סיסמה: {user['password']}",
        ephemeral=True
    )

# /change password
@bot.tree.command(name="change_password", description="שינוי סיסמה")
@app_commands.describe(new_password="הסיסמה החדשה")
async def change_password(interaction: discord.Interaction, new_password: str):
    user_id = interaction.user.id

    if user_id not in users:
        await interaction.response.send_message(
            "❌ אין לך משתמש.", ephemeral=True
        )
        return

    users[user_id]["password"] = new_password
    await interaction.response.send_message(
        "✅ הסיסמה שונתה בהצלחה!",
        ephemeral=True
    )

# /change email
@bot.tree.command(name="change_email", description="שינוי אימייל")
@app_commands.describe(new_email="האימייל החדש")
async def change_email(interaction: discord.Interaction, new_email: str):
    user_id = interaction.user.id

    if user_id not in users:
        await interaction.response.send_message(
            "❌ אין לך משתמש.", ephemeral=True
        )
        return

    users[user_id]["email"] = new_email
    await interaction.response.send_message(
        "✅ האימייל שונה בהצלחה!",
        ephemeral=True
    )

# /delete
@bot.tree.command(name="delete", description="מחיקת המשתמש שלך")
async def delete(interaction: discord.Interaction):
    user_id = interaction.user.id

    if user_id not in users:
        await interaction.response.send_message(
            "❌ אין לך משתמש למחיקה.", ephemeral=True
        )
        return

    username = users[user_id]["username"]
    del users[user_id]

    await interaction.response.send_message(
        f"🗑️ המשתמש **{username}** נמחק בהצלחה.",
        ephemeral=True
    )

bot.run("MTQ1MTcwOTExNzUyNDg2OTI5Mg.GN4abI.WVSvv3uocYa6Go34Nxb1aC-Dqe0Dp2USb3Fjhw")

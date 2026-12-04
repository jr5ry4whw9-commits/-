import discord
from discord.ext import commands

# إعداد الصلاحيات (Intents)
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# اسم الرتبة في السيرفر (تأكد أن يطابق الاسم في سيرفرك تماماً)
ROLE_NAME = "متواجد"


@bot.event
async def on_ready():
  print(f"تم تسجيل الدخول باسم: {bot.user}")


# أمر !تسجيل دخول
@bot.command(name="تسجيل_دخول", aliases=["تسجيل-دخول", "تسجيل دخول"])
async def login(ctx):
  role = discord.utils.get(ctx.guild.roles, name=ROLE_NAME)
  if not role:
    await ctx.send(f"⚠️ رتبة '{ROLE_NAME}' غير موجودة في السيرفر!")
    return

  if role in ctx.author.roles:
    await ctx.send(f"⚠️ {ctx.author.mention} أنت مسجل دخولك بالفعل!")
  else:
    await ctx.author.add_roles(role)
    await ctx.send(
        f"✅ {ctx.author.mention} تم تسجيل دخولك بنجاح وأُضيفت لك رتبة"
        f" **{ROLE_NAME}**."
    )


# أمر !تسجيل خروج
@bot.command(name="تسجيل_خروج", aliases=["تسجيل-خروج", "تسجيل خروج"])
async def logout(ctx):
  role = discord.utils.get(ctx.guild.roles, name=ROLE_NAME)
  if not role:
    await ctx.send(f"⚠️ رتبة '{ROLE_NAME}' غير موجودة في السيرفر!")
    return

  if role not in ctx.author.roles:
    await ctx.send(f"⚠️ {ctx.author.mention} أنت غير مسجل كمتواجد حالياً!")
  else:
    await ctx.author.remove_roles(role)
    await ctx.send(
        f"🔴 {ctx.author.mention} تم تسجيل خروجك بنجاح وأُزيلت منك رتبة"
        f" **{ROLE_NAME}**."
    )


# أمر !متواجد
@bot.command(name="متواجد")
async def active_members(ctx):
  role = discord.utils.get(ctx.guild.roles, name=ROLE_NAME)
  if not role:
    await ctx.send(f"⚠️ رتبة '{ROLE_NAME}' غير موجودة في السيرفر!")
    return

  members = role.members
  if not members:
    embed = discord.Embed(
        title="📋 قائمة المتواجدين حالياً",
        description="لا يوجد أي إداري متواجد حالياً 😴",
        color=discord.Color.red(),
    )
    await ctx.send(embed=embed)
  else:
    names = "\n".join([f"• {member.mention}" for member in members])
    embed = discord.Embed(
        title="📋 قائمة المتواجدين حالياً",
        description=f"عدد المتواجدين: **{len(members)}**\n\n{names}",
        color=discord.Color.green(),
    )
    await ctx.send(embed=embed)


# ضع التوكين الجديد الخاص ببوتك هنا داخل علامتي التنصيص
bot.run("MTU3ODQ0MDkzMzQ3NTg4NTA1Ng.GBeRS9.kA666r-5YtZb1IxDNNVnGhsN-zbaYcbMhtxBtw")

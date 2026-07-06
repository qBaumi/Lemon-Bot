import asyncio
import datetime
from functools import partial
from typing import List

import discord, json
from discord.ext import commands, tasks
from discord import app_commands
from discord import ui
from discord.ui import View

from config import guilds
from discord.app_commands import Choice
import cogs.essentialfunctions as es

teamchoices = [
    "VER",
    "OSC",
    "MISA",
    "FMS",
    "M8",
    "ESB",
    "TOG",
    "VVV",
    "GL",
    "SNSH",
    "GXP",
    "PXS",
    "ROSS",
    "CG",
    "GNG",
    "EIQ",
    "GK",
    "Z10",
    "ULF",
    "GSMC",
    "HRTS",
    "VITB",
    "BIG",
    "OTS",
    "BAR",
    "TP",
    "FSK",
    "KCB",
    "USE",
    "BW",
    "ZENA",
    "LR",
    "FNC",
    "G2",
    "GX",
    "KC",
    "MKOI",
    "NAVI",
    "SK",
    "TH",
    "VIT",
    "KCB",
    "SHFT",
    "GEN",
    "JDG",
    "BLG",
    "LYON",
    "BFX",
    "LOUD",
    "TSW",
]

"""
# BIG TOG ROSS USE GK GNG FNE ULF BW BJK MISA BAR GXP HRTS VVV ESB EIQ NBS ANC CG GMB ZENA
teamchoices = [

Choice(name='FSK', value="<:rect843:881875152630059019>"),
    Choice(name='VER', value="<:rect843:881875152630059019>"),
    Choice(name='OSC', value="<:rect843:881875152630059019>"),
    Choice(name='MISA', value="<:rect843:881875152630059019>"),
    Choice(name='FMS', value="<:rect843:881875152630059019>"),
    Choice(name='M8', value="<:rect843:881875152630059019>"),
    Choice(name='ESB', value="<:rect843:881875152630059019>"),
    Choice(name='TOG', value="<:rect843:881875152630059019>"),
    Choice(name='VVV', value="<:rect843:881875152630059019>"),
    Choice(name='GL', value="<:rect843:881875152630059019>"),
    Choice(name='SNSH', value="<:rect843:881875152630059019>"),
    Choice(name='GXP', value="<:rect843:881875152630059019>"),
    Choice(name='PXS', value="<:rect843:881875152630059019>"),
    Choice(name='ROSS', value="<:rect843:881875152630059019>"),
    Choice(name='CG', value="<:rect843:881875152630059019>"),
    Choice(name='GNG', value="<:rect843:881875152630059019>"),
    Choice(name='EIQ', value="<:rect843:881875152630059019>"),
    Choice(name='GK', value="<:rect843:881875152630059019>"),
    Choice(name='Z10', value="<:rect843:881875152630059019>"),
    Choice(name='ULF', value="<:rect843:881875152630059019>"),
    Choice(name='GSMC', value="<:rect843:881875152630059019>"),
    Choice(name='HRTS', value="<:rect843:881875152630059019>"),
    Choice(name='VITB', value="<:rect843:881875152630059019>"),
    Choice(name='BIG', value="<:rect843:881875152630059019>"),


    Choice(name='LR', value="<:LR:1379849357712425051>"),



]

teamchoices2 = [
    Choice(name='OTS', value="<:rect843:881875152630059019>"),
    Choice(name='BAR', value="<:rect843:881875152630059019>"),
    Choice(name='TP', value="<:rect843:881875152630059019>"),
    Choice(name='KCB', value="<:rect843:881875152630059019>"),
    Choice(name='USE', value="<:rect843:881875152630059019>"),
    Choice(name='BW', value="<:rect843:881875152630059019>"),
    Choice(name='ZENA', value="<:rect843:881875152630059019>"),
]
"""
"""

    Choice(name='OTS', value="<:rect843:881875152630059019>"), 
    Choice(name='BAR', value="<:rect843:881875152630059019>"), 
    Choice(name='TP', value="<:rect843:881875152630059019>"), 
    Choice(name='KCB', value="<:rect843:881875152630059019>"), 
    Choice(name='USE', value="<:rect843:881875152630059019>"), 
    Choice(name='BW', value="<:rect843:881875152630059019>"), 
    Choice(name='ZENA', value="<:rect843:881875152630059019>"),


<:FNC:1162308600128086096>
<:GEN:1162308602250399744>
<:JDG:1162308603504508949>
<:KT:1162308604787957781>
<:LNG:1162308607409397770>
<:MAD:1162308610173452298>
<:NRG:1162308612291567686>
<:T1:1162308614413877308>
<:TL:1162308616657829958>
<:WBG:1162308617979048008>
<:BLG:1162308619203784784>
<:C9:1162308621657440267>
<:G2:1162308625763672154>
<:DK:1162308751433404516>
<:BDS:1163070288406265966>
<:GAM:1163070290205614170>
<:SK:1194293686092185660>
<:VIT:1194293912643321866>
<:GX:1194294088862806208>
<:KC:1194294254776885429>
<:RGEX:1194294393692237946>
<:TH:1194294636919926794>

<:est:1233524307112624170>
<:fly:1233524318856675349>
<:loud:1233524344617963591>
<:psg:1233524358543315005>
<:tes:1233524370429972612>


<:100T:1288035748121022484>
<:SHG:1288035797903081503>
<:MOV:1288035876525441097>
<:PAIN:1288035878014287893>
<:VIK:1288035879281098772>
<:HAN:1288035881638428682>
"""
"""
    Choice(name='C9', value="<:C9:1162308621657440267>"),
    Choice(name='KT', value="<:KT:1162308604787957781>"),
    Choice(name='NRG', value="<:NRG:1162308612291567686>"),
    Choice(name='TL', value="<:TL:1162308616657829958>"),
    Choice(name='EST', value="<:EST:1233524307112624170>"),
    Choice(name='LOUD', value="<:LOUD:1233524344617963591>"),
    Choice(name='JDG', value="<:JDG:1162308603504508949>"),

    Choice(name='100T', value="<:100T:1288035748121022484>"),
    Choice(name='HAN', value="<:HAN:1288035881638428682>"),
    Choice(name='MOV', value="<:MOV:1288035876525441097>"),
    Choice(name='PAIN', value="<:PAIN:1288035878014287893>"),
    Choice(name='SHG', value="<:SHG:1288035797903081503>"),
    Choice(name='VIK', value="<:VIK:1288035879281098772>"),
TH, RGE, VIT, KC, SK

"""


def getPointsByUserId(userid):
    points = es.sql_select(f"""SELECT
    SUM(CASE 
    WHEN p.team1 = m.team1 AND p.team2 = m.team2 AND m.bestof = 1 THEN 1
    WHEN p.team1 = m.team1 AND p.team2 = m.team2 AND m.bestof = 2 THEN 2
    WHEN p.team1 = m.team1 AND p.team2 = m.team2 AND m.bestof = 3 THEN 3
    WHEN p.team1 = m.team1 AND p.team2 != m.team2 AND m.bestof = 2 THEN 1
    WHEN p.team1 != m.team1 AND p.team2 = m.team2 AND m.bestof = 2 THEN 1    
    WHEN p.team1 = m.team1 AND p.team2 != m.team2 AND m.bestof = 3 THEN 1
    WHEN p.team1 != m.team1 AND p.team2 = m.team2 AND m.bestof = 3 THEN 1

    ELSE 0 
    END) AS score
    FROM predictions p
    JOIN matches m ON p.matchid = m.matchid
    WHERE m.team1 + m.team2 != 0 AND userid = '{userid}'
    """)
    if not points:
        return 0
    try:
        return int(points[0][0])
    except:
        return 0

predictions_channel_id = 1401250036003897477 # 651364619402739713#
leaderboard_message_id = 1413892124197519442
leaderboard_channel_id = 1401249582507233290
mod_channel_id = 1374450783852167282

class prediction(commands.GroupCog):
    def __init__(self, client):
        self.client = client
        self.lock_prediction_timer.start()

    @commands.has_any_role("Admin", "Staff", "Developer", "Moderator", "Bot Rat")
    @commands.command(name="updateleaderboard")
    async def updateleaderboard(self, ctx):
        await self.update_leaderboard()


    async def update_leaderboard(self):
        channel = await self.client.fetch_channel(leaderboard_channel_id)
        msg = await channel.fetch_message(leaderboard_message_id)
        await msg.edit(embed=await self.getLeaderboardEmbed())




    async def getLeaderboardEmbed(self):
        leaderboard = es.sql_select(f"""SELECT p.userid,
       SUM(CASE 
            WHEN p.team1 = m.team1 AND p.team2 = m.team2 AND m.bestof = 1 THEN 1
            WHEN p.team1 = m.team1 AND p.team2 = m.team2 AND m.bestof = 2 THEN 2
            WHEN p.team1 = m.team1 AND p.team2 = m.team2 AND m.bestof = 3 THEN 3
            WHEN p.team1 = m.team1 AND p.team2 != m.team2 AND m.bestof = 2 THEN 1
            WHEN p.team1 != m.team1 AND p.team2 = m.team2 AND m.bestof = 2 THEN 1    
            WHEN p.team1 = m.team1 AND p.team2 != m.team2 AND m.bestof = 3 THEN 1
            WHEN p.team1 != m.team1 AND p.team2 = m.team2 AND m.bestof = 3 THEN 1
            ELSE 0 
       END) AS score
        FROM predictions p
        JOIN matches m ON p.matchid = m.matchid
        WHERE m.team1 + m.team2 != 0
        GROUP BY p.userid
        ORDER BY score DESC""")
        em = discord.Embed(title="Predictions Leaderboard", colour=discord.Color.from_str("#7a613c"))
        try:
            firstpoints = leaderboard[0][1]
        except:
            return em
        secondpoints = 0
        thirdpoints = 0
        for i, user in enumerate(leaderboard):
            if user[1] < firstpoints:
                secondpoints = user[1]
                break
        for i, user in enumerate(leaderboard):
            if user[1] < secondpoints:
                thirdpoints = user[1]
                break
        def getUsercountWithPoints(points):
            usercount = 0
            for user in leaderboard:
                if user[1] == points:
                    usercount+=1

            return usercount
        ties_firstplace = getUsercountWithPoints(firstpoints)
        ties_secondplace = getUsercountWithPoints(secondpoints)
        ties_thirdplace = getUsercountWithPoints(thirdpoints)
        for i, user in enumerate(leaderboard):
            if i == 10:
                break
            member = await self.client.fetch_user(user[0].decode('utf-8'))
            str = f""
            if i == 0:
                str += "🥇 "
            elif i == 1:
                str += "🥈 "
            elif i == 2:
                str += "🥉 "
            else:
                str += f"{i+1}. "
            str += f"{member.name} with {user[1]} points"
            em.add_field(name=str, value=int(user[1]), inline=False)
        if ties_firstplace >= 2:
            em.add_field(name="Ties for 🥇:", value=f"{ties_firstplace} users have tied for first place with {firstpoints} points", inline=False)
        if ties_secondplace >= 2:
            em.add_field(name="Ties for 🥈:", value=f"{ties_secondplace} users have tied for second place with {secondpoints} points", inline=False)
        if ties_thirdplace >= 2:
            em.add_field(name="Ties for 🥉:", value=f"{ties_thirdplace} users have tied for third place with {thirdpoints} points", inline=False)


        return em

    @commands.has_any_role("Admin", "Staff", "Developer", "Moderator", "Bot Rat")
    @app_commands.command(name="result", description="Put result into a Prediction")
    @app_commands.describe(matchid="The matchid is the last line / footer of the prediction")
    async def result(self, interaction: discord.Interaction, matchid: int, team1score: int, team2score: int):
        es.sql_exec(f"UPDATE matches SET team1={int(team1score)}, team2={int(team2score)} WHERE matchid={int(matchid)}")
        msgid = es.sql_select(f"SELECT messageid FROM matches WHERE matchid={matchid}")[0][0].decode('utf-8')
        channel = await self.client.fetch_channel(predictions_channel_id)
        msg = await channel.fetch_message(msgid)
        embed = msg.embeds[0]
        embed.title = f"{embed.title} | Prediction has ended {team1score} - {team2score}"
        winner = es.sql_select(f"""SELECT
    CASE
        WHEN team1 > team2 THEN team1name
        WHEN team2 > team1 THEN team2name
        ELSE 'Tie or Unknown'
    END AS team_with_higher_score
FROM matches
WHERE matchid = {matchid}
""")[0][0].decode("utf-8")
        embed.add_field(name=f"Winner", value=f"{es.getEmoji(winner)} {winner}", inline=False)
        await msg.edit(embed=embed)
        await interaction.response.send_message(f"Updated Prediction with matchid {matchid}", ephemeral=True)
        await self.update_leaderboard()

    @commands.has_any_role("Admin", "Staff", "Developer", "Moderator", "Bot Rat")
    @app_commands.command(name="edittime", description="Edit time when prediction locks")
    @app_commands.describe(matchid="The matchid is the last line / footer of the prediction")
    async def edittime(self, interaction: discord.Interaction, matchid: int, newtime: str):
        try:
            test = int(newtime)
        except:
            await interaction.response.send_message("Something is wrong with your timestamp!", ephemeral=True)
            return
        es.sql_exec(
            f"UPDATE matches SET timestamp='{int(newtime)}' WHERE matchid={int(matchid)}")
        msgid = es.sql_select(f"SELECT messageid FROM matches WHERE matchid={matchid}")[0][0].decode('utf-8')
        channel = await self.client.fetch_channel(predictions_channel_id)
        msg = await channel.fetch_message(msgid)
        embed = msg.embeds[0]
        embed.description = f"Predictions close when the match begins at <t:{newtime}>"
        await msg.edit(embed=embed)
        await interaction.response.send_message(f"Updated Prediction with matchid {matchid}", ephemeral=True)

    @commands.has_any_role("Admin", "Staff", "Developer", "Moderator", "Bot Rat")
    @commands.command(name="lockprediction")
    async def lockprediction(self, ctx, matchid):
        await self.lock_prediction(matchid)
        await ctx.send("Locked prediction")



    async def lock_prediction(self, matchid):
        msgid = es.sql_select(f"SELECT messageid FROM matches WHERE matchid={matchid}")[0][0].decode('utf-8')
        channel = await self.client.fetch_channel(predictions_channel_id)
        try:
            msg = await channel.fetch_message(msgid)
            view = View.from_message(msg)
            view.children[0].disabled = True
            view.children[1].disabled = True
            await msg.edit(view=view)
        except Exception as e:
            print(e)
        es.sql_exec(f"UPDATE matches SET locked = 1  WHERE matchid={matchid}")

    @tasks.loop(seconds=59)
    async def lock_prediction_timer(self):
        matchids = es.sql_select(f"SELECT matchid FROM matches WHERE timestamp < UNIX_TIMESTAMP(NOW())+600 AND locked = 0;")
        for matchid in matchids:
            matchid = matchid[0]
            await self.lock_prediction(matchid)
            channel = await self.client.fetch_channel(mod_channel_id) # mod channel id
            await channel.send("Prediction was succesfully locked!")
            await asyncio.sleep(1)

    @commands.has_any_role("Admin", "Staff", "Developer", "Moderator", "Bot Rat")
    @commands.command(name="predictionleaderboard")
    async def predictionleaderboard(self, ctx):
        em = discord.Embed(colour=discord.Color.dark_red())
        em.set_image(url="https://media.discordapp.net/attachments/651364619402739713/1163437922310168586/IMG_6763.webp?ex=653f9300&is=652d1e00&hm=88f67c863db9299db094a710e39819fbc390f3cd979bf7c8f3f92dcd638aa12c&=")
        channel = await self.client.fetch_channel(leaderboard_channel_id)
        await channel.send(embed=em)
        em = discord.Embed(colour=discord.Color.from_str("#7a613c"), title="Prediction Info", description=
        """
This new system will make it way easier for everyone to participate in predictions! Keep in mind it is still new and we might experience bugs along the way, so please be patient and let us know if something isn't working for you.

To participate in predictions all you have to do is:
* Go to <#1162712749407731792> 
* Click the button `Pick a winner` for the match you want to predict
* If the match is a Bo3 or Bo5 you will get a message under the prediction that makes you able to pick the result
* If you're unsure what you predicted later you can press `Show my prediction` under the same match and Lemon Bot will tell you what you predicted. 

* You get 1 point if you picked the correct winner 
* You get +1 point if you picked the correct score in a Bo3 game
* You get +2 points if you picked the correct score in a Bo5 game

The predictions will be locked on game start!

__**Prizes**__
🥇 20€ worth of RP
🥈 10€ worth of RP
🥉 Mystery skin
🏅 Rest of top 10 will get 100 Golden Lemons
        """)
        em.set_image(url="https://media.discordapp.net/attachments/651364619402739713/881551188879867954/Intermission.png?width=1440&height=38")
        await channel.send(embed=em)

        em = await self.getLeaderboardEmbed()
        await channel.send(embed=em, view=LeaderboardDropdownView(client=self.client))



    @app_commands.command(name="select", description="Select a prediction result instead of pressing the buttons")
    @app_commands.describe(matchid="MatchID is on the bottom of the Prediction")
    @app_commands.describe(score_team1="e.g. FNC vs G2 - team1 is FNC in this case and team2 is G2")
    @app_commands.describe(score_team2="e.g. FNC vs G2 - team1 is FNC in this case and team2 is G2")
    async def select(self, interaction, matchid: str, score_team1: str, score_team2: str):
        await interaction.response.defer()

        teams = es.sql_select(f"SELECT team1name, team2name, messageid FROM matches WHERE matchid = {matchid}")[0]
        votes_message_id = teams[2].decode("utf-8")
        if score_team1 > score_team2:
            winnerteam = teams[0].decode("utf-8")
            winningscore = (score_team1, score_team2)
        else:
            winnerteam = teams[1].decode("utf-8")
            winningscore = (score_team2, score_team1)
        await update_user_prediction(self.client, interaction, matchid, [teams[0].decode("utf-8"), teams[1].decode("utf-8")], winnerteam, winningscore, votes_message_id)


    @select.autocomplete('matchid')
    async def select_autocomplete_matchid(
            self,
            interaction: discord.Interaction,
            current: str
    ) -> List[app_commands.Choice[str]]:
        currentMatches = es.sql_select(
            f"SELECT matchid FROM matches WHERE timestamp > UNIX_TIMESTAMP(NOW()) AND locked = 0;")
        return [
            Choice(name=str(match[0]), value=str(match[0]))
            for match in currentMatches
        ]

    @select.autocomplete('score_team1')
    async def select_autocomplete(
            self,
            interaction: discord.Interaction,
            current: str
    ) -> List[app_commands.Choice[str]]:

        matchid = interaction.namespace.matchid

        bestof = int(es.sql_select(f"SELECT bestof FROM matches WHERE matchid = {matchid}")[0][0])
        if bestof == 1:
            return [
                Choice(name="0", value="0"),
                Choice(name="1", value="1"),
            ]
        elif bestof == 2:
            return [
                Choice(name="0", value="0"),
                Choice(name="1", value="1"),
                Choice(name="2", value="2"),
            ]
        else:
            return [
                Choice(name="0", value="0"),
                Choice(name="1", value="1"),
                Choice(name="2", value="2"),
                Choice(name="3", value="3"),
            ]


    @select.autocomplete('score_team2')
    async def select_autocomplete_2(
            self,
            interaction: discord.Interaction,
            current: str
    ) -> List[app_commands.Choice[str]]:

        matchid = interaction.namespace.matchid

        bestof = int(es.sql_select(f"SELECT bestof FROM matches WHERE matchid = {matchid}")[0][0])
        if bestof == 1 and int(interaction.namespace.score_team1) == 1:
            return [
                Choice(name="0", value="0")
            ]
        if bestof == 1 or bestof == 2 and int(interaction.namespace.score_team1) == 2:
            return [
                Choice(name="0", value="0"),
                Choice(name="1", value="1"),
            ]
        elif bestof == 2 or bestof == 3 and int(interaction.namespace.score_team1) == 3:
            return [
                Choice(name="0", value="0"),
                Choice(name="1", value="1"),
                Choice(name="2", value="2"),
            ]

        else:
            return [
                Choice(name="0", value="0"),
                Choice(name="1", value="1"),
                Choice(name="2", value="2"),
                Choice(name="3", value="3"),
            ]


    async def create_helper(self, interaction, team1: Choice[str], team2: str, bestof: str, matchbegin_timestamp: str):
        try:
            test = int(matchbegin_timestamp)
        except:
            await interaction.response.send_message("Something is wrong with your timestamp!", ephemeral=True)
            return

        em = discord.Embed(colour=discord.Color.from_rgb(255, 255, 255), title=f"{team1} vs {team2}", description=f"Predictions close when the match begins at <t:{matchbegin_timestamp}>")
        em.add_field(name=f"{es.getEmoji(team1)} Votes for {team1}", value="0")
        em.add_field(name=f"{es.getEmoji(team2)} Votes for {team2}", value="0")
        # Calculate the new matchid value separately
        new_matchid = es.sql_select("SELECT COALESCE(MAX(matchid), 0) + 1 FROM matches")[0][0]
        # Use the calculated new_matchid value in the INSERT statement
        es.sql_exec(f"INSERT INTO matches (matchid, messageid, team1, team2, timestamp, team1name, team2name, bestof) VALUES ({new_matchid}, '0', 0, 0, '{matchbegin_timestamp}', '{team1}', '{team2}', {int(bestof.value)});")
        matchid = es.sql_select(f"SELECT MAX(matchid) FROM matches")[0][0]
        view = PredictionDropdownViewBestofOne(self.client, [team1, team2], matchid, int(bestof.value))
        em.set_footer(text=f"MatchID: {str(new_matchid)}")
        msg = await interaction.channel.send(embed=em, view=view)
        es.sql_exec(f"UPDATE matches SET messageid='{msg.id}' WHERE matchid = {new_matchid}")
        await interaction.response.send_message("Successfully created prediction", ephemeral=True)


    @commands.has_any_role("Admin", "Staff", "Developer", "Moderator", "Bot Rat")
    @app_commands.choices(bestof=[
        Choice(name="Best of 1", value="1"),
        Choice(name="Best of 3", value="2"),
        Choice(name="Best of 5", value="3"),
    ])
    @app_commands.command(name="create", description="Create a prediction")
    @app_commands.describe(matchbegin_timestamp="Use `/timestamp` to get a timestamp for the date and time or a website")
    async def create(self, interaction, team1: str, team2: str, bestof: Choice[str], matchbegin_timestamp: str):
        await self.create_helper(interaction, team1, team2, bestof, matchbegin_timestamp)



"""
    @create.autocomplete('team1')
    async def team1_autocomplete(
            self,
            interaction: discord.Interaction,
            current: str
    ) -> List[app_commands.Choice[str]]:
        return [
            team
            for team in teamchoices if current.lower() in team.lower()
        ]
    @create.autocomplete('team2')
    async def team1_autocomplete(
            self,
            interaction: discord.Interaction,
            current: str
    ) -> List[app_commands.Choice[str]]:
        return [
            team
            for team in teamchoices if current.lower() in team.lower()
        ]
"""


class PredictionUserSelectView(discord.ui.View):
    def __init__(self, client):
        # Pass the timeout in the initilization of the super class
        super().__init__(timeout=None)
        self.add_item(ShowPredictionsByUserSelect(client))

async def getAllPredictionsByUser(interaction, user):
    mypredictions = es.sql_select(f"""        
    SELECT p.team1, p.team2, m.team1name, m.team2name, timestamp,
    (CASE 
        WHEN m.team1 = 0 AND m.team2 = 0 THEN ':white_circle:'
        WHEN p.team1 = m.team1 AND p.team2 = m.team2 AND m.bestof = 1 THEN ':green_circle:'
        WHEN p.team1 = m.team1 AND p.team2 = m.team2 AND m.bestof = 2 THEN ':green_circle:'
        WHEN p.team1 = m.team1 AND p.team2 = m.team2 AND m.bestof = 3 THEN ':green_circle:'
        WHEN p.team1 = m.team1 AND p.team2 != m.team2 AND m.bestof = 2 THEN ':orange_circle:'
        WHEN p.team1 != m.team1 AND p.team2 = m.team2 AND m.bestof = 2 THEN ':orange_circle:' 
        WHEN p.team1 = m.team1 AND p.team2 != m.team2 AND m.bestof = 3 THEN ':orange_circle:'
        WHEN p.team1 != m.team1 AND p.team2 = m.team2 AND m.bestof = 3 THEN ':orange_circle:'
        ELSE ':red_circle:'
       END) AS emoji
    FROM predictions p
    JOIN matches m ON p.matchid = m.matchid
    WHERE userid = '{user.id}'
    ORDER BY timestamp
    """)
    str = f"{user} currently has **{getPointsByUserId(user.id)}** points\n"
    try:
        last_date = f"{datetime.date.fromtimestamp(int(mypredictions[0][4].decode('utf-8'))).day}-{datetime.date.fromtimestamp(int(mypredictions[0][4].decode('utf-8'))).month}"
    except:
        em = discord.Embed(title=f"All Predictions of {user}", colour=discord.Color.dark_red(), description=str)
        await interaction.response.send_message(embed=em, ephemeral=True)
        return
    #print(f"{last_date.day}-{last_date.month}")
    first_msg = True
    sendtitle = True
    embeds = []
    for prediction in mypredictions:
        day_month = f"{datetime.date.fromtimestamp(int(prediction[4].decode('utf-8'))).day}-{datetime.date.fromtimestamp(int(prediction[4].decode('utf-8'))).month}"
        if first_msg:
            str += f"\n**{last_date}**\n"
            first_msg = False
            str += f"{prediction[5]} **{prediction[2].decode('utf-8')}** vs **{prediction[3].decode('utf-8')}** | **{prediction[0]}** - **{prediction[1]}**\n"
            continue
        if len(str) > 1300:
            if sendtitle:
                em = discord.Embed(title=f"All Predictions of {user}", colour=discord.Color.dark_red(), description=str)
                #await interaction.response.send_message(embed=em, ephemeral=True)
                embeds.append(em)
                sendtitle = False
            else:
                em = discord.Embed(colour=discord.Color.dark_red(), description=str)
                embeds.append(em)
                #await interaction.response.send_message(embed=em, ephemeral=True)
            str = ""

        if last_date != day_month and prediction != mypredictions[len(mypredictions)-1]:
            last_date = day_month
            str += f"\n**{day_month}**\n"
        str += f"{prediction[5]} **{prediction[2].decode('utf-8')}** vs **{prediction[3].decode('utf-8')}** | **{prediction[0]}** - **{prediction[1]}**\n"

    if str != "":
        em = discord.Embed(colour=discord.Color.dark_red(), description=str)
        embeds.append(em)
    await interaction.response.send_message(embeds=embeds, ephemeral=True)


class LeaderboardDropdownView(discord.ui.View):
    def __init__(self, client):
        # Pass the timeout in the initilization of the super class
        super().__init__(timeout=None)
        self.client = client
        showallmypredictionsbutton = discord.ui.Button(label="Show all my Predictions", style=discord.ButtonStyle.grey, custom_id=f"showallmypredictions")
        showallmypredictionsbutton.callback = self.showallmypredictions
        self.add_item(showallmypredictionsbutton)
        self.add_item(ShowPredictionsByUserSelect(client))

    async def showallmypredictions(self, interaction):
        await getAllPredictionsByUser(interaction, interaction.user)
        #await interaction.response.send_message(f"You have currently selected **{mypredictions[0]} - {mypredictions[1]}** for **{mypredictions[2].decode('utf-8')}** vs **{mypredictions[3].decode('utf-8')}**", ephemeral=True)

class PredictionDropdownViewBestofOne(discord.ui.View):
    def __init__(self, client, teams, matchid, bestof):
        # Pass the timeout in the initilization of the super class
        super().__init__(timeout=None)

        # Adds the dropdown to our view object.
        self.add_item(PredictionSelectBestofOne(client, teams, matchid, bestof))

        showmypredictionsbutton = discord.ui.Button(label="Show my Prediction", style=discord.ButtonStyle.grey, custom_id=f"showmyprediction")
        showmypredictionsbutton.callback = partial(self.showmyprediction, matchid=matchid)
        self.add_item(showmypredictionsbutton)

    async def showmyprediction(self, interaction, matchid):
        await interaction.response.defer()
        mypredictions = es.sql_select(f"""        
        SELECT p.team1, p.team2, m.team1name, m.team2name
        FROM predictions p
        JOIN matches m ON p.matchid = m.matchid
        WHERE p.matchid = {matchid} AND userid = '{interaction.user.id}'
        """)
        if mypredictions:
            mypredictions = mypredictions[0]
            await interaction.followup.send(f"You have currently selected **{mypredictions[0]} - {mypredictions[1]}** for **{mypredictions[2].decode('utf-8')}** vs **{mypredictions[3].decode('utf-8')}**", ephemeral=True)
        else:
            await interaction.followup.send(f"**You haven't selected a winner for this prediction yet!**", ephemeral=True)

class PredictionViewScoreButtons(discord.ui.View):
    def __init__(self, client, teams, matchid, bestof, winnerteam, votes_message_id):
        # Pass the timeout in the initilization of the super class
        super().__init__(timeout=None)
        self.client = client
        self.teams = teams
        self.matchid = matchid
        self.bestof = bestof
        self.votes_message_id = votes_message_id

        if int(bestof) == 2:
            options = [(2, 0), (2, 1)]
        else:
            options = [(3, 0), (3, 1), (3, 2)]
        for option in options:
            button = discord.ui.Button(label=f"{option[0]} - {option[1]}", style=discord.ButtonStyle.green, custom_id=f"scoreoption_{option[0]}_{option[1]}")
            button.callback = partial(self.selectScore, matchid=matchid, option=option, winnerteam=winnerteam)
            self.add_item(button)

    async def selectScore(self, interaction, matchid, winnerteam,  option):
        await interaction.response.defer()
        await update_user_prediction(self.client, interaction, matchid, self.teams, winnerteam, option, self.votes_message_id)

class ShowPredictionsByUserSelect(discord.ui.UserSelect):
    def __init__(self, client):
        self.client = client
        super().__init__(placeholder='Show Predictions of', min_values=1, max_values=1, custom_id=f'predictionuserselect')

    async def callback(self, interaction: discord.Interaction):
        await getAllPredictionsByUser(interaction, self.values[0])


class PredictionSelectBestofOne(discord.ui.Select):
    def __init__(self, client, teams, matchid, bestof):
        self.client = client
        self.teams = teams
        self.matchid = matchid
        self.bestof = bestof
        options = [
            discord.SelectOption(label=teams[0], description=f"Pick {teams[0]} as winner"),
            discord.SelectOption(label=teams[1], description=f"Pick {teams[1]} as winner"),
        ]
        super().__init__(placeholder='Pick a winner', min_values=1, max_values=1,
                         options=options, custom_id=f'predictionselectbestofone')

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.defer()
        if self.bestof == 1:
            await update_user_prediction(self.client, interaction, self.matchid, self.teams, self.values[0], (1, 0), interaction.message.id)
        else:
            await interaction.followup.send(f"You've picked **{self.values[0]}** as **winner**. What score will they finish?", view=PredictionViewScoreButtons(self.client, self.teams, self.matchid, self.bestof, self.values[0], interaction.message.id), ephemeral=True)

async def update_user_prediction(client, interaction, matchid, teams, winnerteam, winningscore, votes_message_id):
    oldPrediction = es.sql_select(
        f"SELECT * FROM predictions WHERE userid = {interaction.user.id} AND matchid = {matchid}")

    if winnerteam == teams[0]:
        team1score = winningscore[0]
        team2score = winningscore[1]
    else:
        team1score = winningscore[1]
        team2score = winningscore[0]

    #print(f"TEAM 1 {teams[0].name} {team1score}")
    #print(f"TEAM 1 {teams[1].name} {team2score}")

    # check if prediction is already in
    if oldPrediction:
        oldPrediction = oldPrediction[0]
        #print(f"{int(winningscore[0])} == {int(oldPrediction[2])} and {winnerteam} == {teams[0]} and {winningscore[1]} == {oldPrediction[3]}")
        if int(team1score) == int(oldPrediction[2]) and winnerteam == teams[0] and int(team2score) == int(oldPrediction[3]) or int(team1score) == int(oldPrediction[2]) and winnerteam == teams[1] and int(team2score) == int(oldPrediction[3]):
            await interaction.followup.send(
                f"You've already choosen {teams[0]} vs {teams[1]} | {team1score} - {team2score}\n**Try to click Show my Prediction!**", ephemeral=True)
            return

    if not oldPrediction:
        es.sql_exec(
            f"INSERT INTO predictions(userid, matchid, team1, team2) VALUES('{interaction.user.id}', {int(matchid)}, {team1score}, {team2score})")
    else:
        es.sql_exec(
            f"UPDATE predictions SET team1={team1score}, team2={team2score} WHERE userid = '{interaction.user.id}' AND matchid = {matchid}")
    await interaction.followup.send(f"You predicted **{teams[0]} vs {teams[1]} | {team1score} - {team2score}**", ephemeral=True)
    await update_votes(client, matchid, votes_message_id)

# limit update votes because of rate limiting
updatevotecounter = 0

async def update_votes(client, matchid, msgid):

    # limit update votes because of rate limiting
    global updatevotecounter
    updatevotecounter += 1
    if updatevotecounter < 5:
        return
    votes = es.sql_select(f"""SELECT
SUM(CASE WHEN m.team1 > m.team2 THEN 1 ELSE 0 END) AS team1_score,
SUM(CASE WHEN m.team2 > m.team1 THEN 1 ELSE 0 END) AS team2_score
FROM predictions m WHERE matchid={matchid};""")[0]
    channel = await client.fetch_channel(predictions_channel_id)
    msg = await channel.fetch_message(msgid)
    embed = msg.embeds[0]
    field1name = embed.fields[0].name
    field2name = embed.fields[1].name
    embed.clear_fields()
    embed.add_field(name=field1name, value=int(votes[0]))
    embed.add_field(name=field2name, value=int(votes[1]))
    await msg.edit(embed=embed)

    updatevotecounter = 0

async def setup(client):
    await client.add_cog(prediction(client), guilds=guilds)
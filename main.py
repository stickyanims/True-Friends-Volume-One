import pygame # type: ignore
import time
import cv2 # type: ignore
import save
import asyncio
import pywintypes
import win32api
import win32con
import screeninfo
monitor = screeninfo.get_monitors()[0]

try:
    lang = save.lang
    chapter0complete = save.chapter0complete
    chapter1complete = save.chapter1complete
    chapter2complete = save.chapter2complete
    chapter3complete = save.chapter3complete
    chapter4complete = save.chapter4complete

    ideal_friend = save.idealfriend
    icons_of_russia = save.iconsofrussia
    my_hero = save.myhero
    my_hometown_icon = save.myhometown
    gpomc = save.gpomc
    nerves_burned = save.nervesburned
    died_by_ignoring = save.diedbyignoring
    completed_not = save.completed0
except AttributeError:
    savefile = open("save.py", "w")
    savefile.write(f"lang = 'eng'\nchapter0complete = False\nchapter1complete = False\nchapter2complete = False\nchapter3complete = False\nchapter4complete = False\n\nidealfriend = False\niconsofrussia = False\nmyhero = False\nmyhometown = False\nnervesburned = False\ndiedbyignoring = False\ngpomc = False\ncompleted0 = False")
    savefile.close()

    lang = save.lang
    chapter0complete = save.chapter0complete
    chapter1complete = save.chapter1complete
    chapter2complete = save.chapter2complete
    chapter3complete = save.chapter3complete
    chapter4complete = save.chapter4complete

    ideal_friend = save.idealfriend
    icons_of_russia = save.iconsofrussia
    my_hero = save.myhero
    my_hometown_icon = save.myhometown
    gpomc = save.gpomc
    nerves_burned = save.nervesburned
    died_by_ignoring = save.diedbyignoring
    completed_not = save.completed0

    print("WARNING! Your save file was accidentaly erased. The game rewrited it, but you'll have to play it from a scratch. :(")
    print("Ваше сохранение случайно стёрло само себя, поэтому мы его восстановили. Но вам придется проходить игру с нуля :(")

pygame.init()
scr = pygame.display.set_mode((640, 480), pygame.FULLSCREEN)
screen_r = scr.get_rect()
pygame.display.set_caption("True Friends: Volume One")

# colors
white = (255, 255, 255)
black = (0, 0, 0)
gray = (186, 186, 186)

#Error screen
errorbg = pygame.image.load("images/pygame_error_eng.png")
errorbg_rect = errorbg.get_rect(topleft=(0,0))
errorbgr = pygame.image.load("images/pygame_error_rus.png")
errorbgr_rect = errorbgr.get_rect(topleft=(0,0))

async def error():
    if lang == "rus":
        scr.blit(errorbgr, errorbgr_rect)
    if lang == "eng":
        scr.blit(errorbg, errorbg_rect)
    pygame.display.update()

    while 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
# Fonts
f1 = pygame.font.Font(None, 36)
f2 = pygame.font.Font(None, 28)
f3 = pygame.font.Font(None, 48)

#music
try:
    menu_theme = pygame.mixer.Sound("music/menu.wav")
    tutorial_theme = pygame.mixer.Sound("music/tutorial.wav")
    chapter = pygame.mixer.Sound("music/chapter.wav")
    isplash = pygame.mixer.Sound("music/intro.mp3")
    ussr = pygame.mixer.Sound("music/ussr.mp3")
    nouvelle0 = pygame.mixer.Sound("music/bg1.mp3")
    nouvelle1 = pygame.mixer.Sound("music/bg2.mp3")
    nouvelle_avokado = pygame.mixer.Sound("music/mrabokado.mp3")
    nouvelle4 = pygame.mixer.Sound("music/bg5.mp3")
    ringtone = pygame.mixer.Sound("music/ringtone.mp3")
    nah = pygame.mixer.Sound("music/nah.wav")
    creds_theme = pygame.mixer.Sound("music/tf-creds.wav")
except pygame.error:
    error()

#voice
try:
    if lang == 'eng':
        hiser = pygame.mixer.Sound("music/voice/if/en/hisergey.wav")
        hellotimur0 = pygame.mixer.Sound("music/voice/if/en/hellotimur.mp3")
        iseet = pygame.mixer.Sound("music/voice/if/en/isee.wav")
        ialsothink = pygame.mixer.Sound("music/voice/if/en/ialsothink.mp3")
        defendhimself = pygame.mixer.Sound("music/voice/if/en/defendhimself.wav")
        girls = pygame.mixer.Sound("music/voice/if/en/girls.mp3")
        anyone = pygame.mixer.Sound("music/voice/if/en/anyone.wav")
        friendshould = pygame.mixer.Sound("music/voice/if/en/friendshould.mp3")
        inmymind = pygame.mixer.Sound("music/voice/if/en/inmyminds.wav")
        idontthink = pygame.mixer.Sound("music/voice/if/en/idontthink.mp3")
        personexist = pygame.mixer.Sound("music/voice/if/en/personexists.wav")
        theirsins = pygame.mixer.Sound("music/voice/if/en/theirsins.mp3")
        whatdoyouwant = pygame.mixer.Sound("music/voice/if/en/whatdoyouwant.wav")
        goodguy = pygame.mixer.Sound("music/voice/if/en/goodconversationalist.mp3")
        whydoyouthink = pygame.mixer.Sound("music/voice/if/en/whydoyou.wav")
        wereflawed = pygame.mixer.Sound("music/voice/if/en/wereflawed.mp3")
        stoparguing = pygame.mixer.Sound("music/voice/if/en/stoparguing.wav")
        letsgo = pygame.mixer.Sound("music/voice/if/en/letsgo.mp3")

        hiser1 = pygame.mixer.Sound("music/voice/ior/en/hisergey.wav")
        hellotimur1 = pygame.mixer.Sound("music/voice/ior/en/hellotimur.mp3")
        listen = pygame.mixer.Sound("music/voice/ior/en/lisen.wav")
        bear = pygame.mixer.Sound("music/voice/ior/en/bear.mp3")
        serios = pygame.mixer.Sound("music/voice/ior/en/serious.wav")
        kidding = pygame.mixer.Sound("music/voice/ior/en/kidding.mp3")
        mausoleum = pygame.mixer.Sound("music/voice/ior/en/mausoleus.wav")
        ostankino = pygame.mixer.Sound("music/voice/ior/en/ostankino.mp3")
        bridge = pygame.mixer.Sound("music/voice/ior/en/stpitor.wav")
        motherland = pygame.mixer.Sound("music/voice/ior/en/motherland.mp3")
        kolhoz = pygame.mixer.Sound("music/voice/ior/en/kolhoz.wav")
        indeed = pygame.mixer.Sound("music/voice/ior/en/indeed.mp3")
        smth = pygame.mixer.Sound("music/voice/ior/en/cxomthing.wav")
        okaybye = pygame.mixer.Sound("music/voice/ior/en/bye.mp3")
        byebye = pygame.mixer.Sound("music/voice/ior/en/bye.wav")
        chill = pygame.mixer.Sound("music/voice/ior/en/chill.mp3")
        wait = pygame.mixer.Sound("music/voice/ior/en/wait.mp3")
        avokado = pygame.mixer.Sound("music/voice/ior/en/abokado.mp3")

        hello2 = pygame.mixer.Sound("music/voice/mh/en/hello.mp3")
        mel = pygame.mixer.Sound("music/voice/mh/en/melstroy.mp3")
        lol = pygame.mixer.Sound("music/voice/mh/en/lololoshka.mp3")
        craft = pygame.mixer.Sound("music/voice/mh/en/minecraft.mp3")
        real = pygame.mixer.Sound("music/voice/mh/en/real.mp3")
        birth = pygame.mixer.Sound("music/voice/mh/en/birth.mp3")
        plot = pygame.mixer.Sound("music/voice/mh/en/video.mp3")
        why = pygame.mixer.Sound("music/voice/mh/en/thatswhy.mp3")
        bye1 = pygame.mixer.Sound("music/voice/mh/en/goodbye.mp3")
        shorts = pygame.mixer.Sound("music/voice/mh/en/short.mp3")
        neverminds = pygame.mixer.Sound("music/voice/mh/en/nevermind.mp3")

        hello3 = pygame.mixer.Sound("music/voice/mhi/en/hello.ogg")
        council = pygame.mixer.Sound("music/voice/mhi/en/council.ogg")
        october = pygame.mixer.Sound("music/voice/mhi/en/october.ogg")
        february = pygame.mixer.Sound("music/voice/mhi/en/february.ogg")
        became = pygame.mixer.Sound("music/voice/mhi/en/became.ogg")
        bye2 = pygame.mixer.Sound("music/voice/mhi/en/bye.ogg")
        shorttoo = pygame.mixer.Sound("music/voice/mhi/en/short.mp3")
        timurcalls = pygame.mixer.Sound("music/voice/mhi/en/timurcalls.mp3")
        again = pygame.mixer.Sound("music/voice/mhi/en/again.mp3")
        onemore = pygame.mixer.Sound("music/voice/mhi/en/ignoreit.mp3")
        imdone = pygame.mixer.Sound("music/voice/mhi/en/thatsit.mp3")
        accept = pygame.mixer.Sound("music/voice/mhi/en/callbegin.mp3")

        whatsup = pygame.mixer.Sound("music/voice/gpomc/en/wassup.mp3")
        kindof = pygame.mixer.Sound("music/voice/gpomc/en/kindof.wav")
        among = pygame.mixer.Sound("music/voice/gpomc/en/among.mp3")
        putinv = pygame.mixer.Sound("music/voice/gpomc/en/putin.wav")
        obvious = pygame.mixer.Sound("music/voice/gpomc/en/captain.mp3")
        doyouknow = pygame.mixer.Sound("music/voice/gpomc/en/whodoyou.wav")
        vladimir = pygame.mixer.Sound("music/voice/gpomc/en/lenin.mp3")
        stalin = pygame.mixer.Sound("music/voice/gpomc/en/stal-in.wav") # нет блять стояковский
        notice = pygame.mixer.Sound("music/voice/gpomc/en/overtalking.mp3")
        nutcrack = pygame.mixer.Sound("music/voice/gpomc/en/nutcracker.wav") # НЕ ЛОМАЙ МНЕ ЯЙЦА
        space = pygame.mixer.Sound("music/voice/gpomc/en/space.mp3")
        michael = pygame.mixer.Sound("music/voice/gpomc/en/jackson.wav") # michael jackson ref!!
        somuch = pygame.mixer.Sound("music/voice/gpomc/en/hyperinflation.mp3")
        faulty = pygame.mixer.Sound("music/voice/gpomc/en/fault.wav") # во всем виноваты евреи (russian meme)
        somethingelse = pygame.mixer.Sound("music/voice/gpomc/en/gotit.mp3")
        primer = pygame.mixer.Sound("music/voice/gpomc/en/primer.wav")
    else: #more russian will come later
        hello2 = pygame.mixer.Sound("music/voice/mh/ru/hello.mp3")
        mel = pygame.mixer.Sound("music/voice/mh/ru/melstroy.mp3")
        lol = pygame.mixer.Sound("music/voice/mh/ru/lololoshka.mp3")
        craft = pygame.mixer.Sound("music/voice/mh/ru/minecraft.mp3")
        real = pygame.mixer.Sound("music/voice/mh/ru/real.mp3")
        birth = pygame.mixer.Sound("music/voice/mh/ru/birth.mp3")
        plot = pygame.mixer.Sound("music/voice/mh/ru/video.mp3")
        why = pygame.mixer.Sound("music/voice/mh/ru/thatswhy.mp3")
        bye1 = pygame.mixer.Sound("music/voice/mh/ru/goodbye.mp3")
        shorts = pygame.mixer.Sound("music/voice/mh/ru/short.mp3")
        neverminds = pygame.mixer.Sound("music/voice/mh/ru/nevermind.mp3")

        hello3 = pygame.mixer.Sound("music/voice/mhi/ru/hello.ogg")
        council = pygame.mixer.Sound("music/voice/mhi/ru/council.ogg")
        october = pygame.mixer.Sound("music/voice/mhi/ru/october.ogg")
        february = pygame.mixer.Sound("music/voice/mhi/ru/february.ogg")
        became = pygame.mixer.Sound("music/voice/mhi/ru/became.ogg")
        bye2 = pygame.mixer.Sound("music/voice/mhi/ru/bye.ogg")
        shorttoo = pygame.mixer.Sound("music/voice/mhi/ru/short.mp3")
        timurcalls = pygame.mixer.Sound("music/voice/mhi/ru/timurcalls.mp3")
        again = pygame.mixer.Sound("music/voice/mhi/ru/again.mp3")
        onemore = pygame.mixer.Sound("music/voice/mhi/ru/ignoreit.mp3")
        imdone = pygame.mixer.Sound("music/voice/mhi/ru/thatsit.mp3")
        accept = pygame.mixer.Sound("music/voice/mhi/ru/callbegin.mp3")
except pygame.error:
    error()

hisergey0 = f2.render("", 1, white)

kidding0 = f2.render("No, I am kidding, I know a place called the Mausoleum.", 1, white)
kidding1 = f2.render("There lies the body of one of the most respected men", 1, white)
kidding2 = f2.render("in Russia. That's where Lenin lies.", 1, white)

kidding0r = f2.render("Нет, шучу! Я знаю такое место как Мавзолей. Там лежит", 1, white)
kidding1r = f2.render("тело одного из самых уважаемых людей, Владимира Ленина.", 1, white)

speech_rect0 = hisergey0.get_rect(topleft = (20, 370))
speech_rect1 = hisergey0.get_rect(topleft = (20, 400))
speech_rect2 = hisergey0.get_rect(topleft = (20, 430))

langtext = f3.render("Language", 1, white)
langtextr = f3.render("Язык", 1, white)
langtext_rect = langtext.get_rect(topleft = (100, 180))
langtextr_rect = langtext.get_rect(topleft = (150, 180))

fulltext = f3.render("Fullscreen", 1, white)
fulltextr = f3.render("Полный экран", 1, white)
fulltext_rect = fulltext.get_rect(topleft = (90, 240))
fulltextr_rect = fulltextr.get_rect(topleft = (140, 240))

noskip = f2.render("NOT SKIPPABLE", 1, white)
noskipr = f2.render("НЕЛЬЗЯ ПРОПУСТИТЬ", 1, white)
noskip_rect = noskip.get_rect(bottomright = (600, 40))
noskipr_rect = noskipr.get_rect(bottomright = (600, 40))

bg = pygame.image.load("images/bg_eng.png")
bg_rect = bg.get_rect(topleft=(0,0))
sebg = pygame.image.load("images/settings_eng.png")
sebg_rect = bg.get_rect(topleft=(0,0))
tutorbg = pygame.image.load("images/tutorial_eng.png")
tutorbg_rect = bg.get_rect(topleft=(0,0))
savebg = pygame.image.load("images/saving_eng.png")
savebg_rect = bg.get_rect(topleft=(0,0))
loadbg = pygame.image.load("images/loading_eng.png")
loadbg_rect = bg.get_rect(topleft=(0,0))
pausebg = pygame.image.load("images/pause_eng.png")
pausebg_rect = pausebg.get_rect(topleft=(0,0))

bgr = pygame.image.load("images/bg_rus.png")
bgr_rect = bg.get_rect(topleft=(0,0))
sebgr = pygame.image.load("images/settings_rus.png")
sebgr_rect = bg.get_rect(topleft=(0,0))
tutorbgr = pygame.image.load("images/tutorial_rus.png")
tutorbgr_rect = bg.get_rect(topleft=(0,0))
savebgr = pygame.image.load("images/saving_rus.png")
savebgr_rect = bg.get_rect(topleft=(0,0))
loadbgr = pygame.image.load("images/loading_rus.png")
loadbgr_rect = bg.get_rect(topleft=(0,0))
pausebgr = pygame.image.load("images/pause_rus.png")
pausebgr_rect = pausebgr.get_rect(topleft=(0,0))

abg = pygame.image.load("images/achievements.png")
abg_rect = abg.get_rect(topleft=(0,0))

if_eng = f2.render("Complete 1st episode", 1, black)
if_rus = f2.render("Дослушать первый эпизод", 1, black)
if_rect = if_eng.get_rect(topleft=(15,55))
ior_eng = f2.render("Complete 2nd episode", 1, black)
ior_rus = f2.render("Дослушать второй эпизод", 1, black)
ior_rect = ior_eng.get_rect(topleft=(15,155))
mh_eng = f2.render("Complete 3rd episode", 1, black)
mh_rus = f2.render("Дослушать третий эпизод", 1, black)
mh_rect = mh_eng.get_rect(topleft=(15,265))
mhi_eng = f2.render("Complete 4th episode", 1, black)
mhi_rus = f2.render("Дослушать четвертый эпизод", 1, black)
mhi_rect = mhi_eng.get_rect(topleft=(15,365))
gpomc_eng = f2.render("Complete 5th episode", 1, black)
gpomc_rus = f2.render("Дослушать пятый эпизод", 1, black)
gpomc_rect = gpomc_eng.get_rect(topleft=(335,45))
c_eng = f2.render("Complete all episodes", 1, black)
c_rus = f2.render("Дослушать все эпизоды", 1, black)
c_rect = c_eng.get_rect(topleft=(335,365))

nb_eng = f2.render("Ignore Timur's call", 1, black)
nb_rus = f2.render("Отложить трубку Тимуру", 1, black)
nb_rect = nb_eng.get_rect(topleft=(335,145))
dbi_eng = f2.render("Forget about Timur", 1, black)
dbi_rus = f2.render("Забыть о Тимуре", 1, black)
dbi_rect = dbi_eng.get_rect(topleft=(335,265))

unlocked_text = f2.render("Unlocked", 1, (68, 138, 15))
unlockedr_text = f2.render("Открыто", 1, (68, 138, 15))

#backgrounds
chapter1ebg = pygame.image.load("images/chapter1_eng.png")
chapter1ebg_rect = chapter1ebg.get_rect(topleft=(0,0))
chapter2ebg = pygame.image.load("images/chapter2_eng.png")
chapter2ebg_rect = chapter1ebg.get_rect(topleft=(0,0))
chapter3ebg = pygame.image.load("images/chapter3_eng.png")
chapter3ebg_rect = chapter1ebg.get_rect(topleft=(0,0))
chapter4ebg = pygame.image.load("images/chapter4_eng.png")
chapter4ebg_rect = chapter1ebg.get_rect(topleft=(0,0))
chapter5ebg = pygame.image.load("images/chapter5_eng.png")
chapter5ebg_rect = chapter1ebg.get_rect(topleft=(0,0))

chapter1ebgr = pygame.image.load("images/chapter1_rus.png")
chapter1ebgr_rect = chapter1ebg.get_rect(topleft=(0,0))
chapter2ebgr = pygame.image.load("images/chapter2_rus.png")
chapter2ebgr_rect = chapter1ebg.get_rect(topleft=(0,0))
chapter3ebgr = pygame.image.load("images/chapter3_rus.png")
chapter3ebgr_rect = chapter1ebg.get_rect(topleft=(0,0))
chapter4ebgr = pygame.image.load("images/chapter4_rus.png")
chapter4ebgr_rect = chapter1ebg.get_rect(topleft=(0,0))
chapter5ebgr = pygame.image.load("images/chapter5_rus.png")
chapter5ebgr_rect = chapter1ebg.get_rect(topleft=(0,0))

bg1 = pygame.image.load("images/bg.jpg")
bg1_rect = bg1.get_rect(topleft=(-500, -300))
bg2 = pygame.image.load("images/bg1.jpg")
bg2_rect = bg2.get_rect(topleft=(-500, -300))
bg3 = pygame.image.load("images/bg2.jpg")
bg3_rect = bg3.get_rect(topleft=(0, -300))
splash = pygame.image.load("images/splash.png")
splash_rect = splash.get_rect(topleft=(0,0))
intro = pygame.image.load("images/intro.png")
intro_rect = intro.get_rect(topleft=(0,0))

#hometown icon
build = pygame.image.load("images/build.jpg")
build_rect = build.get_rect(topleft=(-200, -125))
vtz = pygame.image.load("images/vtz.jpg")
vtz_rect = vtz.get_rect(topleft=(-200, -125))

timur_room = pygame.image.load("images/timur_room.jpg")
timur_room_rect = timur_room.get_rect(topleft=(-300, -300))
sergey_room = pygame.image.load("images/sergey_room.jpg")
sergey_room_rect = sergey_room.get_rect(topleft=(-500, -300))
sergey_ussr = pygame.image.load("images/sergey_ussr.jpg")
sergey_ussr_rect = sergey_ussr.get_rect(topleft=(-500, -300))

# Replica
replica = pygame.image.load("images/dialog.png")
replica_rect = replica.get_rect(topleft=(0, 350))

left = pygame.image.load("images/speaker.png")
left_rect = replica.get_rect(topleft=(0, 320))

timur = f1.render("Timur", 1, white)
timurr = f1.render("Тимур", 1, white)
timur_rect = timur.get_rect(center = (50, 335))
sergey = f1.render("Sergey", 1, white)
sergeyr = f1.render("Сергей", 1, white)
mravokado = f1.render("MrABOKADO", 1, white)

# animating
text_speed = 50
async def text_animate(string):
    text = ''
    for i in range(len(string)):
        text += string[i]
        text_surface = f2.render(text, True, white)
        text_rect = speech_rect0
        scr.blit(replica, replica_rect)
        scr.blit(text_surface, text_rect)
        pygame.display.flip()
        pygame.time.wait(text_speed)
    await asyncio.sleep(0)

alpha = 0
fade_speed = 4
fade_out = True

# Characters
character0 = pygame.image.load("images/timur.png")
character0 = pygame.transform.scale(character0, (character0.get_width() // 4, character0.get_height() // 4))
character0.set_colorkey(white)
character0_rect = character0.get_rect(bottomleft=(-50, 450))

character1 = pygame.image.load("images/sergey.png")
character1 = pygame.transform.scale(character1, (character1.get_width() // 4, character1.get_height() // 4))
character1.set_colorkey(white)
character1_rect = character1.get_rect(bottomleft=(-50, 450))

character2 = pygame.image.load("images/sergey1.png")
character2 = pygame.transform.scale(character2, (character2.get_width() // 4, character2.get_height() // 4))
character2.set_colorkey(white)
character2_rect = character2.get_rect(bottomleft=(-50, 450))

character3 = pygame.image.load("images/sergey2.png")
character3 = pygame.transform.scale(character3, (character3.get_width() // 4, character3.get_height() // 4))
character3.set_colorkey(white)
character3_rect = character3.get_rect(bottomleft=(-50, 450))

character4 = pygame.image.load("images/sergey_wtf.png")
character4 = pygame.transform.scale(character4, (character4.get_width() // 4, character4.get_height() // 4))
character4.set_colorkey(white)
character4_rect = character4.get_rect(bottomleft=(-50, 450))

character5 = pygame.image.load("images/timur1.png")
character5 = pygame.transform.scale(character5, (character5.get_width() // 4, character5.get_height() // 4))
character5.set_colorkey(white)
character5_rect = character5.get_rect(bottomleft=(-50, 450))

character6 = pygame.image.load("images/timur_wtf.png")
character6 = pygame.transform.scale(character6, (character6.get_width() // 4, character6.get_height() // 4))
character6.set_colorkey(white)
character6_rect = character6.get_rect(bottomleft=(-50, 450))

character7 = pygame.image.load("images/abokado.png")
character7_rect = character7.get_rect(bottomleft=(-50, 525))

character8 = pygame.image.load("images/abokado1.png")
character8_rect = character8.get_rect(bottomleft=(-150, 525))


mels = pygame.image.load("images/melstroy.jpg")
mels_rect = mels.get_rect(topleft=(360, 50))
lolo = pygame.image.load("images/lololoshka.jpg")
lolo_rect = mels.get_rect(topleft=(340, 50))
roman = pygame.image.load("images/roman.jpg")
roman_rect = mels.get_rect(topleft=(360, 50))

clock = pygame.time.Clock()

#buttons
playe_surface = pygame.Surface((150, 50))
playetext = f1.render("New Game", True, (0, 0, 0))
playetext_rect = playetext.get_rect(
    center=(playe_surface.get_width() /2, 
            playe_surface.get_height()/2))
playe_rect = pygame.Rect(30, 345, 150, 50)
playe_surface.fill((72, 217, 110))

settings_surface = pygame.Surface((150, 50))
settingstext = f1.render("Settings", True, (0, 0, 0))
settingstext_rect = playetext.get_rect(center=(85, 25))
settings_rect = pygame.Rect(245, 345, 150, 50)
settings_surface.fill((66, 135, 245))

exit_surface = pygame.Surface((150, 50))
exittext = f1.render("Quit", True, (0, 0, 0))
exittext_rect = exittext.get_rect(
    center=(exit_surface.get_width() /2, 
            exit_surface.get_height()/2))
exit_rect = pygame.Rect(460, 345, 150, 50)
exit_surface.fill((245, 100, 100))

load_surface = pygame.Surface((150, 50))
loadtext = f1.render("Load Game", True, (0, 0, 0))
loadtext_rect = exittext.get_rect(center=(35, 25))
load_rect = pygame.Rect(345, 405, 150, 50)
load_surface.fill((255, 167, 59))

back_surface = pygame.Surface((150, 50))
backtext = f1.render("Back", True, (0, 0, 0))
backtext_rect = backtext.get_rect(
    center=(back_surface.get_width() /2, 
            back_surface.get_height()/2))
back_rect = pygame.Rect(30, 345, 150, 50)
back_surface.fill((23, 42, 212))

tutorial_surface = pygame.Surface((150, 50))
tutorialtext = f1.render("Tutorial", True, (0, 0, 0))
tutorialtext_rect = tutorialtext.get_rect(
    center=(tutorial_surface.get_width() /2, 
            tutorial_surface.get_height()/2))
tutorial_rect = pygame.Rect(200, 345, 150, 50)
tutorial_surface.fill((52, 235, 149))

playr_surface = pygame.Surface((150, 50))
playrtext = f1.render("Новая игра", True, (0, 0, 0))
playrtext_rect = playrtext.get_rect(
    center=(playr_surface.get_width() /2, 
            playr_surface.get_height()/2))
playr_rect = pygame.Rect(30, 345, 150, 50)
playr_surface.fill((72, 217, 110))

settingsr_surface = pygame.Surface((150, 50))
settingsrtext = f1.render("Настройки", True, (0, 0, 0))
settingsrtext_rect = playetext.get_rect(center=(75, 25))
settingsr_rect = pygame.Rect(245, 345, 150, 50)
settingsr_surface.fill((66, 135, 245))

exitr_surface = pygame.Surface((150, 50))
exitrtext = f1.render("Выйти", True, (0, 0, 0))
exitrtext_rect = exitrtext.get_rect(
    center=(exitr_surface.get_width() /2, 
            exitr_surface.get_height()/2))
exitr_rect = pygame.Rect(460, 345, 150, 50)
exitr_surface.fill((245, 100, 100))

backr_surface = pygame.Surface((150, 50))
backrtext = f1.render("Назад", True, (0, 0, 0))
backrtext_rect = backtext.get_rect(topleft = (35, 10))
backr_rect = pygame.Rect(30, 345, 150, 50)
backr_surface.fill((23, 42, 212))

tutorialr_surface = pygame.Surface((150, 50))
tutorialrtext = f1.render("Обучение", True, (0, 0, 0))
tutorialrtext_rect = tutorialtext.get_rect(topleft=(17, 12))
tutorialr_rect = pygame.Rect(200, 345, 150, 50)
tutorialr_surface.fill((52, 235, 149))

loadr_surface = pygame.Surface((150, 50))
loadrtext = f1.render("Загрузить", True, (0, 0, 0))
loadrtext_rect = exittext.get_rect(center=(45, 25))
loadr_rect = pygame.Rect(345, 405, 150, 50)
loadr_surface.fill((255, 167, 59))

achieve_surface = pygame.Surface((150, 50))
achievetext = f1.render("Efforts", True, (0, 0, 0))
achievetext_rect = achievetext.get_rect(
    center=(achieve_surface.get_width() /2, 
            achieve_surface.get_height()/2))
achieve_rect = pygame.Rect(145, 405, 150, 50)
achieve_surface.fill((229, 52, 235))

achiever_surface = pygame.Surface((150, 50))
achievertext = f1.render("Dостижения", True, (0, 0, 0))
achievertext_rect = achievertext.get_rect(
    center=(achiever_surface.get_width() /2, 
            achiever_surface.get_height()/2))
achiever_rect = pygame.Rect(145, 405, 150, 50)
achiever_surface.fill((229, 52, 235))

rus = pygame.image.load("images/rus.png")
eng = pygame.image.load("images/eng.png")

phone = pygame.image.load("images/phone.png")
phone_rect = phone.get_rect(topleft=(370, 125))
decline = pygame.image.load("images/decline.png")
answer = pygame.image.load("images/answer.png")
seton_s = pygame.image.load("images/setting_on.png")
setoff_s = pygame.image.load("images/setting_off.png")

class Button():
	def __init__(self, x, y, image, scale):
		width = image.get_width()
		height = image.get_height()
		self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
		self.rect = self.image.get_rect()
		self.rect.topleft = (x, y)
		self.clicked = False

	def draw(self, surface):
		action = False
		#get mouse position
		pos = pygame.mouse.get_pos()

		#check mouseover and clicked conditions
		if self.rect.collidepoint(pos):
			if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
				self.clicked = True
				action = True

		if pygame.mouse.get_pressed()[0] == 0:
			self.clicked = False

		#draw button on screen
		surface.blit(self.image, (self.rect.x, self.rect.y))

		return action
    
eng_button = Button(280, 160, eng, 1)
rus_button = Button(400, 160, rus, 1)
decline_button = Button(457, 255, decline, 1)
answer_button = Button(387, 255, answer, 1)
seton = Button(280, 215, seton_s, 1)
setoff = Button(400, 215, setoff_s, 1)

# MAIN MENU
async def menu():
    if lang == "eng":
        scr.blit(bg, bg_rect)
        playe_surface.blit(playetext, playetext_rect)
        scr.blit(playe_surface, (playe_rect.x, playe_rect.y))
        settings_surface.blit(settingstext, settingstext_rect)
        scr.blit(settings_surface, (settings_rect.x, settings_rect.y))
        exit_surface.blit(exittext, exittext_rect)
        scr.blit(exit_surface, (exit_rect.x, exit_rect.y))
        load_surface.blit(loadtext, loadtext_rect)
        scr.blit(load_surface, (load_rect.x, load_rect.y))
        achieve_surface.blit(achievetext, achievetext_rect)
        scr.blit(achieve_surface, (achieve_rect.x, achieve_rect.y))

    if lang == "rus":
        scr.blit(bgr, bgr_rect)
        playr_surface.blit(playrtext, playrtext_rect)
        scr.blit(playr_surface, (playr_rect.x, playr_rect.y))
        settingsr_surface.blit(settingsrtext, settingsrtext_rect)
        scr.blit(settingsr_surface, (settingsr_rect.x, settingsr_rect.y))
        exitr_surface.blit(exitrtext, exitrtext_rect)
        scr.blit(exitr_surface, (exitr_rect.x, exitr_rect.y))
        loadr_surface.blit(loadrtext, loadrtext_rect)
        scr.blit(loadr_surface, (loadr_rect.x, loadr_rect.y))
        achiever_surface.blit(achievertext, achievertext_rect)
        scr.blit(achiever_surface, (achiever_rect.x, achiever_rect.y))
    pygame.display.update()
    await asyncio.sleep(0)

    while 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if settings_rect.collidepoint(event.pos):
                    await settings()
                if settingsr_rect.collidepoint(event.pos):
                    await settings()
                if exit_rect.collidepoint(event.pos):
                    devmode = pywintypes.DEVMODEType()
                    devmode.PelsWidth = monitor.width
                    devmode.PelsHeight = monitor.height
                    devmode.Fields = win32con.DM_PELSWIDTH | win32con.DM_PELSHEIGHT
                    win32api.ChangeDisplaySettings(devmode, 0)
                    quit()
                if exitr_rect.collidepoint(event.pos):
                    devmode = pywintypes.DEVMODEType()
                    devmode.PelsWidth = monitor.width
                    devmode.PelsHeight = monitor.height
                    devmode.Fields = win32con.DM_PELSWIDTH | win32con.DM_PELSHEIGHT
                    win32api.ChangeDisplaySettings(devmode, 0)
                    quit()
                if playe_rect.collidepoint(event.pos):
                    await play_game()
                if playr_rect.collidepoint(event.pos):
                    await play_game()
                if load_rect.collidepoint(event.pos):
                    await move_to_chapter()
                if loadr_rect.collidepoint(event.pos):
                    await move_to_chapter()
                if achieve_rect.collidepoint(event.pos):
                    await achievements()
                if achiever_rect.collidepoint(event.pos):
                    await achievements()
        pygame.display.flip()
        await asyncio.sleep(0)

async def achievements():
    scr.blit(abg, abg_rect)
    if lang == "eng":
        if ideal_friend == False:
            scr.blit(if_eng, if_rect)
        elif ideal_friend == True:
            scr.blit(unlocked_text, if_rect)
        if icons_of_russia == False:
            scr.blit(ior_eng, ior_rect)
        elif icons_of_russia == True:
            scr.blit(unlocked_text, ior_rect)
        if my_hero == False:
            scr.blit(mh_eng, mh_rect)
        else:
            scr.blit(unlocked_text, mh_rect)
        if my_hometown_icon == False:
            scr.blit(mhi_eng, mhi_rect)
        else:
            scr.blit(unlocked_text, mhi_rect)
        if gpomc == False:
            scr.blit(gpomc_eng, gpomc_rect)
        else:
            scr.blit(unlocked_text, gpomc_rect)
        if nerves_burned == False:
            scr.blit(nb_eng, nb_rect)
        else:
            scr.blit(unlocked_text, nb_rect)
        if died_by_ignoring == False:
            scr.blit(dbi_eng, dbi_rect)
        else:
            scr.blit(unlocked_text, dbi_rect)
        if completed_not == False:
            scr.blit(c_eng, c_rect)
        else:
            scr.blit(unlocked_text, c_rect)
    if lang == "rus":
        if ideal_friend == False:
            scr.blit(if_rus, if_rect)
        elif ideal_friend == True:
            scr.blit(unlockedr_text, if_rect)
        if icons_of_russia == False:
            scr.blit(ior_rus, ior_rect)
        else:
            scr.blit(unlockedr_text, ior_rect)
        if my_hero == False:
            scr.blit(mh_rus, mh_rect)
        else:
            scr.blit(unlockedr_text, mh_rect)
        if my_hometown_icon == False:
            scr.blit(mhi_rus, mhi_rect)
        else:
            scr.blit(unlockedr_text, mhi_rect)
        if gpomc == False:
            scr.blit(gpomc_rus, gpomc_rect)
        else:
            scr.blit(unlockedr_text, gpomc_rect)
        if nerves_burned == False:
            scr.blit(nb_rus, nb_rect)
        else:
            scr.blit(unlockedr_text, nb_rect)
        if died_by_ignoring == False:
            scr.blit(dbi_rus, dbi_rect)
        else:
            scr.blit(unlockedr_text, dbi_rect)
        if completed_not == False:
            scr.blit(c_rus, c_rect)
        else:
            scr.blit(unlockedr_text, c_rect)
    pygame.display.update()

    while 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    await menu()
        await asyncio.sleep(0)
    
async def settings():
    global lang, monitor
    save.lang = lang
    if lang == "eng":
        scr.blit(sebg, sebg_rect)
        scr.blit(langtext, langtext_rect)
        scr.blit(fulltext, fulltext_rect)
        back_surface.blit(backtext, backtext_rect)
        scr.blit(back_surface, (back_rect.x, back_rect.y))
        tutorial_surface.blit(tutorialtext, tutorialtext_rect)
        scr.blit(tutorial_surface, (tutorial_rect.x, tutorial_rect.y))
    if lang == "rus":
        scr.blit(sebgr, sebgr_rect)
        scr.blit(langtextr, langtext_rect)
        scr.blit(fulltextr, fulltextr_rect)
        backr_surface.blit(backrtext, backrtext_rect)
        scr.blit(backr_surface, (backr_rect.x, backr_rect.y))
        tutorialr_surface.blit(tutorialrtext, tutorialrtext_rect)
        scr.blit(tutorialr_surface, (tutorialr_rect.x, tutorialr_rect.y))

    rus_button.draw(scr)
    eng_button.draw(scr)
    seton.draw(scr)
    setoff.draw(scr)
    pygame.display.update()

    while 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if back_rect.collidepoint(event.pos):
                    await menu()
                if backr_rect.collidepoint(event.pos):
                    await menu()
                if tutorial_rect.collidepoint(event.pos):
                    await tutorial()
                if tutorialr_rect.collidepoint(event.pos):
                    await tutorial()
                if rus_button.draw(scr):
                    lang = "rus"
                    savefile = open("save.py", "w")
                    savefile.write(f"lang = '{lang}'\nchapter0complete = {chapter0complete}\nchapter1complete = {chapter1complete}\nchapter2complete = {chapter2complete}\nchapter3complete = {chapter3complete}\nchapter4complete = {chapter4complete}\n\nidealfriend = {ideal_friend}\niconsofrussia = {icons_of_russia}\nmyhero = {my_hero}\nmyhometown = {my_hometown_icon}\nnervesburned = {nerves_burned}\ndiedbyignoring = {died_by_ignoring}\ngpomc = {gpomc}\ncompleted0 = {completed_not}")
                    savefile.close()
                    await menu()
                if eng_button.draw(scr):
                    lang = "eng"
                    savefile = open("save.py", "w")
                    savefile.write(f"lang = '{lang}'\nchapter0complete = {chapter0complete}\nchapter1complete = {chapter1complete}\nchapter2complete = {chapter2complete}\nchapter3complete = {chapter3complete}\nchapter4complete = {chapter4complete}\n\nidealfriend = {ideal_friend}\niconsofrussia = {icons_of_russia}\nmyhero = {my_hero}\nmyhometown = {my_hometown_icon}\nnervesburned = {nerves_burned}\ndiedbyignoring = {died_by_ignoring}\ngpomc = {gpomc}\ncompleted0 = {completed_not}")
                    savefile.close()
                    await menu()
                if seton.draw(scr):
                    devmode = pywintypes.DEVMODEType()
                    devmode.PelsWidth = 640
                    devmode.PelsHeight = 480
                    devmode.Fields = win32con.DM_PELSWIDTH | win32con.DM_PELSHEIGHT
                    win32api.ChangeDisplaySettings(devmode, 0)
                    await menu()
                if setoff.draw(scr):
                    devmode = pywintypes.DEVMODEType()
                    devmode.PelsWidth = monitor.width
                    devmode.PelsHeight = monitor.height
                    devmode.Fields = win32con.DM_PELSWIDTH | win32con.DM_PELSHEIGHT
                    win32api.ChangeDisplaySettings(devmode, 0)
                    await menu()
        await asyncio.sleep(0)

async def tutorial():
    menu_theme.stop()
    tutorial_theme.play(-1)
    if lang == "eng":
        scr.blit(tutorbg, tutorbg_rect)
    if lang == "rus":
        scr.blit(tutorbgr, tutorbgr_rect)
    pygame.display.update()

    while 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    tutorial_theme.stop()
                    menu_theme.play(-1)
                    await settings()
        await asyncio.sleep(0)

async def play_game():
    chapter0complete = False
    chapter1complete = False
    chapter2complete = False
    chapter3complete = False
    chapter4complete = False

    savefile = open("save.py", "w")
    savefile.write(f"lang = '{lang}'\nchapter0complete = {chapter0complete}\nchapter1complete = {chapter1complete}\nchapter2complete = {chapter2complete}\nchapter3complete = {chapter3complete}\nchapter4complete = {chapter4complete}\n\nidealfriend = {ideal_friend}\niconsofrussia = {icons_of_russia}\nmyhero = {my_hero}\nmyhometown = {my_hometown_icon}\nnervesburned = {nerves_burned}\ndiedbyignoring = {died_by_ignoring}\ngpomc = {gpomc}\ncompleted0 = {completed_not}")
    savefile.close()
    menu_theme.stop()
    if lang == "eng":
        scr.blit(loadbg, loadbg_rect)
    if lang == "rus":
        scr.blit(loadbgr, loadbgr_rect)
    pygame.display.update()
    time.sleep(1)
    await move_to_chapter()

async def move_to_chapter():
    pygame.mixer.stop()
    with open("save.py") as savefile:
        exec(savefile.read())
    chapter.play()
    if save.chapter0complete == False:
        if lang == "eng":
            scr.blit(chapter1ebg, chapter1ebg_rect)
        if lang == "rus":
            scr.blit(chapter1ebgr, chapter1ebgr_rect)
        pygame.display.update()
        time.sleep(2)
        await dialog_0_0()
    if save.chapter0complete == True:
        if save.chapter4complete == True:
            nah.play()
            time.sleep(2)
            await menu()

        if save.chapter3complete == True:
            if lang == "eng":
                scr.blit(chapter5ebg, chapter5ebg_rect)
            if lang == "rus":
                scr.blit(chapter5ebgr, chapter5ebgr_rect)
            pygame.display.update()
            time.sleep(2)
            await dialog_4_0()

        if save.chapter2complete == True:
            if lang == "eng":
                scr.blit(chapter4ebg, chapter4ebg_rect)
            if lang == "rus":
                scr.blit(chapter4ebgr, chapter4ebgr_rect)
            pygame.display.update()
            time.sleep(2)
            await dialog_3_0()

        elif save.chapter1complete == True:
            if lang == "eng":
                scr.blit(chapter3ebg, chapter3ebg_rect)
            if lang == "rus":
                scr.blit(chapter3ebgr, chapter3ebgr_rect)
            pygame.display.update()
            time.sleep(2)
            await dialog_2_0()

        if lang == "eng":
            scr.blit(chapter2ebg, chapter2ebg_rect)
        if lang == "rus":
            scr.blit(chapter2ebgr, chapter2ebgr_rect)
        pygame.display.update()
        time.sleep(2)
        await dialog_1_0()
    
    while 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
        await asyncio.sleep(0)

async def pause():
    pygame.mixer.stop()
    if lang == "eng":
        scr.blit(pausebg, pausebg_rect)
    if lang == "rus":
        scr.blit(pausebgr, pausebgr_rect)
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_SPACE:
                    if save.chapter0complete == False:
                        await dialog_0_0()
                    elif save.chapter0complete == True:
                        if save.chapter3complete == True:
                            await dialog_4_0()
                        elif save.chapter2complete == True:
                            await dialog_3_0()
                        elif save.chapter1complete == True:
                            await dialog_2_0()

                        await dialog_1_0()
                elif event.key == pygame.K_ESCAPE:
                    menu_theme.play(-1)
                    await menu()

async def dialog_0_0():
    nouvelle0.set_volume(0.05)
    nouvelle0.play(-1)
    hiser.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Hi, Sergey. I got a question. What's your ideal mate?")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Привет, Сергей! Вопрос: каков твой идеальный друг?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_0_1()
         
async def dialog_0_1():
    hellotimur0.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Hello there, Timur. I think that an ideal friend is an ordinary\nfriend with your interests.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Привет, Тимур! Я думаю, что идеальный друг - это\nтот же друг, только c одинаковыми интересами.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_0_2()

async def dialog_0_2():
    iseet.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("I see. I think an ideal friend is a loyal and kind person.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Ясно. Я думаю, что идеальный друг - лояльный и добрый\nчеловек.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_3()

async def dialog_0_3():
    ialsothink.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Good. I also think a perfect friend is a friend who can run\naway from bad people quickly.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Хорошо. Я также думаю, что идеальный друг - тот,\nкто сможет убежать от плохих людей.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_4()

async def dialog_0_4():
    defendhimself.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("I don't agree with you. He doesn't have to be just like that.\nIt can be a friend who can defend himself and his mate.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("He соглашусь c тобой. Он может и не уметь\nэтого. Он просто может защитить себя и друга.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_5()

async def dialog_0_5():
    girls.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("I don't really agree with you. It also has to be a boy.\nGirls are bad friends.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("He совсем соглашусь. Идеальный друг должен быть\nмальчиком. От девочек вряд ли чего-то можно ожидать.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_6()

async def dialog_0_6():
    anyone.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("But why do you think it has to be just a boy? Anyone\ncan be a friend. And girls can be good friends too.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Ho почему? Каждый может быть чьим-то другом, девчонки\nв том числе.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_7()

async def dialog_0_7():
    friendshould.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Okay. Also, this friend should dress in an unusual way.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Окей. Также этот друг должен одеваться необычно.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_8()

async def dialog_0_8():
    inmymind.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("I agree. In my mind, the perfect friend should look the way\nhe wants to look. But not too outstanding.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Солидарен. По моему, идеальный друг должен выглядеть\nтак, как он захочет. Ho не слишком сногшибательно.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_9()

async def dialog_0_9():
    idontthink.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("But I don't think there's such a thing as a perfect mate.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Ho я не думаю, что есть ОДИН идеальный друг.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_10()

async def dialog_0_10():
    personexist.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("You mean you don't think such a person exists?")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("To есть таковых попросту... не существует?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_11()

async def dialog_0_11():
    theirsins.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("No, I don't, because everyone has their sins.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("У каждого есть свой грешок, поэтому нет.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_12()

async def dialog_0_12():
    whatdoyouwant.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("What do you want from a perfect mate? I want\nunderstanding and kindness.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Что ты хочешь от идеального друга? Я хочу\nпонимания и доброты.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_13()

async def dialog_0_13():
    goodguy.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("And I want a friend who's a good conversationalist,\nwho understands and supports me.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("A я хочу хорошего собеседника, понимающего\nи поддерживающего меня.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_14()

async def dialog_0_14():
    whydoyouthink.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Cool. But why do you think there's no such thing as a\nperfect mate? Everyone's definition of perfect is different.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Круто, но почему c твоей точки зрения, идеального\nдруга нет? У каждого понимание идеального разное.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_15()

async def dialog_0_15():
    wereflawed.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("I just knew a lot of people, and they all were flawed.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Каждый человек, которого я знал, имел свой грешок.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_16()

async def dialog_0_16():
    stoparguing.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Well then, let's stop arguing. These are just our opinions.\nLet's go for a walk then.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Тогда давай перестанем спорить и пойдем в парк? Это просто\nнаши мнения.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    pause()
                if event.key == pygame.K_SPACE:
                    pygame.mixer.pause()
                    await dialog_0_18()
                if event.key == pygame.K_RETURN:
                    await dialog_0_17()

async def dialog_0_17():
    scr.blit(bg1, bg1_rect)
    scr.blit(character4, character4_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("*what in the world happened to his voice?*")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("*что у него с голосом?*")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    nouvelle0.play(-1)
                    await dialog_0_18()

async def dialog_0_18():
    letsgo.play()
    scr.blit(bg1, bg1_rect)
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Yeah, okay. Let's go to the park.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Да, давай.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_0_19()

async def dialog_0_19():
    scr.blit(bg1, bg1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        await text_animate("After three hours of walking, they decided to go to...\nWait, whose house again?")
    if lang == "rus":
        await text_animate("После трех часов прогулки, они зашли к...\nСтоп, к кому ещё раз?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    save.chapter0complete = True
                    savefile = open("save.py", "w")
                    savefile.write(f"lang = '{lang}'\nchapter0complete = True\nchapter1complete = False\nchapter2complete = False\nchapter3complete = False\nchapter4complete = False\n\nidealfriend = {ideal_friend}\niconsofrussia = {icons_of_russia}\nmyhero = {my_hero}\nmyhometown = {my_hometown_icon}\nnervesburned = {nerves_burned}\ndiedbyignoring = {died_by_ignoring}\ngpomc = {gpomc}\ncompleted0 = {completed_not}")
                    savefile.close()
                    pygame.mixer.stop()
                    if lang == "eng":
                        scr.blit(savebg, loadbg_rect)
                    if lang == "rus":
                        scr.blit(savebgr, loadbgr_rect)
                    pygame.display.update()
                    time.sleep(1)
                    await move_to_chapter()

async def dialog_1_0():
    nouvelle1.set_volume(0.05)
    nouvelle1.play(-1)
    hiser1.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Hi, Sergey!")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Хай, Сергей!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_1()

async def dialog_1_1():
    hellotimur1.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Hello there, Timur!")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Привет, Тимур!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_2()

async def dialog_1_2():
    listen.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Listen, what sights do you know in Russia?")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Слушай, какие достопримечательности в России ты знаешь?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_3()

async def dialog_1_3():
    nouvelle1.stop()
    bear.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("I know 2 sights: balalaika and bear.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Знаю парочку: балалайка и медведь.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_4()

async def dialog_1_4():
    global text_speed
    text_speed = 100
    serios.play()
    scr.blit(timur_room,timur_room_rect)
    scr.blit(character6, character6_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("...Are you serious?")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("...Ты серьёзно?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_5()

async def dialog_1_5():
    global text_speed
    text_speed = 50
    nouvelle1.play(-1)
    kidding.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character3, character3_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(noskip, noskip_rect)
        scr.blit(sergey, timur_rect)
        await text_animate("No, I am kidding, I know a place called the Mausoleum.\nThere lies the body of one of the most respected men\nin Russia. That's where Lenin lies.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        scr.blit(noskipr, noskip_rect)
        await text_animate("Нет, шучу! Я знаю такое место как Мавзолей. Там лежит\nтело одного из самых уважаемых людей, Владимира Ленина.")
    pygame.display.update()
    nouvelle1.stop()
    ussr.play()
    scr.blit(sergey_ussr,(0,0))
    scr.blit(character3, character3_rect)
    scr.blit(replica, replica_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        scr.blit(kidding0, speech_rect0)
        scr.blit(kidding1, speech_rect1)
        scr.blit(kidding2, speech_rect2)
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        scr.blit(kidding0r, speech_rect0)
        scr.blit(kidding1r, speech_rect1)
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_6()

async def dialog_1_6():
    ussr.stop()
    nouvelle1.play(-1)
    mausoleum.play()
    scr.blit(timur_room,timur_room_rect)
    scr.blit(character5, character5_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("And the mausoleum itself is in Red Square, on which\nthe Kremlin stands, which is also square. What other\nsquares do you know?")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Сам Мавзолей находится в Красной площади, где стоит\nКремль, который тоже площадь. Какие ещё площади ты знаешь?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_7()

async def dialog_1_7():
    ostankino.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("I know about the Ostankino Tower. It's the tallest TV tower\nin Europe and Russia.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Я знаю Останкинскую телебашню. Это самая высокая\nтелебашня в Европе и России.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_8()

async def dialog_1_8():
    bridge.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character5, character5_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("And there are sliding bridges in St Petersburg. But in addition\nto that, there's also a palace square, in the middle of which\nstands the Alexander Column.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("В Питере есть разводные мосты. Вдобавок к этому, там есть\nДворцовая площадь, в середине которой стоит\nАлександровская колонна.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_9()

async def dialog_1_9():
    motherland.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Also in Volgograd there is one of the biggest monuments\ndedicated to the Great Patriotic War: Motherland.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("В Волгограде есть один из больших памятников,\nпосвящённых Великой отечественной войне: Родина-Мать.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_10()

async def dialog_1_10():
    kolhoz.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character5, character5_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("In addition, there are no less famous monuments in Moscow.\nFor example, the monument Worker and Kolkhoznitsa and the\nmonument to Peter l.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Вдобавок к этому, есть не менее известные памятники в\nМоскве. Например, памятник 'Работник и Колхозница'\nи памятник Пётру Первому.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_11()

async def dialog_1_11():
    indeed.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Yep. Russia has a lot of sights indeed.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("У России и вправду много достопримечательностей.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_12()

async def dialog_1_12():
    smth.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Yes. Let's call again later and talk about something else.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Точно. Давай созвонимся позже и поговорим о чём-нибудь ещё.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_13()

async def dialog_1_13():
    okaybye.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Yeah, okay. Bye!")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Окей. Пока!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_14()

async def dialog_1_14():
    byebye.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Bye-bye.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Пока.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_15()

async def dialog_1_15():
    chill.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Now I can finally get some chill...")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Наконец-то могу отдохнуть...")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_16()

async def dialog_1_16():
    wait.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character3, character3_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Wait a sec!")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Стоямба!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_1_17()

async def dialog_1_17():
    avokado.play()
    scr.blit(sergey_room,(0,0))
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Did MrABOKADO upload something, didn't he? Let's watch it!")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("MrABOKADO что-то выложил, так ведь? Давайте смотреть!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    save.chapter1complete = True
                    savefile = open("save.py", "w")
                    savefile.write(f"lang = '{lang}'\nchapter0complete = True\nchapter1complete = True\nchapter2complete = False\nchapter3complete = False\nchapter4complete = False\n\nidealfriend = {ideal_friend}\niconsofrussia = {icons_of_russia}\nmyhero = {my_hero}\nmyhometown = {my_hometown_icon}\nnervesburned = {nerves_burned}\ndiedbyignoring = {died_by_ignoring}\ngpomc = {gpomc}\ncompleted0 = {completed_not}")
                    pygame.mixer.stop()
                    if lang == "eng":
                        scr.blit(savebg, loadbg_rect)
                    if lang == "rus":
                        scr.blit(savebgr, loadbgr_rect)
                    pygame.display.update()
                    time.sleep(1)
                    await move_to_chapter()

async def dialog_2_0():
    nouvelle_avokado.set_volume(0.5)
    nouvelle_avokado.play(-1)
    hello2.play()
    scr.blit(bg2, bg2_rect)
    scr.blit(character7, character7_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("Hi everyone! I'd like to tell you about my hero.")
    if lang == "rus":
        await text_animate("Всем привет! Я бы хотел рассказать о своем герое.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_1()

async def dialog_2_1():
    mel.play()
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    scr.blit(mels, mels_rect)
    if lang == "eng":
        await text_animate("And this is Melstroy!")
    if lang == "rus":
        await text_animate("И это Мелстрой!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_2()

async def dialog_2_2():
    lol.play()
    scr.blit(bg2, bg2_rect)
    scr.blit(character8, character8_rect)
    scr.blit(replica, replica_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    scr.blit(lolo, lolo_rect)
    if lang == "eng":
        await text_animate("Ha-ha, kidding! It's Lololoshka.")
    if lang == "rus":
        await text_animate("Ага, шучу! Это Лололошка.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_3()

async def dialog_2_3():
    craft.play()
    scr.blit(bg2, bg2_rect)
    scr.blit(character7, character7_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("He has been recording Minecraft for 11 years.")
    if lang == "rus":
        await text_animate("Он записывает Minecraft уже как 11 лет.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_4()

async def dialog_2_4():
    real.play()
    scr.blit(bg2, bg2_rect)
    scr.blit(character7, character7_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    scr.blit(roman, roman_rect)
    if lang == "eng":
        await text_animate("His real name is Roman Filchenkov.")
    if lang == "rus":
        await text_animate("В реальности он Роман Фильченков.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_5()

async def dialog_2_5():
    birth.play()
    scr.blit(bg2, bg2_rect)
    scr.blit(character7, character7_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("His birthday is at April 17th. He was born in 1998\nin St. Petersburg.")
    if lang == "rus":
        await text_animate("Его день рождения 17-го апреля. Он родился в 1998 году\nв Санкт Петербурге.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_6()

async def dialog_2_6():
    plot.play()
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("He has interesting videos and a walkthrough with a plot,\nwhich is rare for this game.")
    if lang == "rus":
        await text_animate("У него интересные видео и прохождения с сюжетом, что\nявляется редкостью для этой игры.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_7()

async def dialog_2_7():
    why.play()
    scr.blit(bg2, bg2_rect)
    scr.blit(character8, character8_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("That's why he's my hero.")
    if lang == "rus":
        await text_animate("Поэтому он мой герой.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_8()

async def dialog_2_8():
    bye2.play()
    scr.blit(bg2, bg2_rect)
    scr.blit(character7, character7_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("That's all, goodbye.")
    if lang == "rus":
        await text_animate("На этом всё, всем пока!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_9()

async def dialog_2_9():
    shorts.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character3, character3_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("Everything's cool, but why is video short?!")
    if lang == "rus":
        await text_animate("Всё это, конечно, круто, но почему видео КОРОТКОЕ?!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_2_10()

async def dialog_2_10():
    neverminds.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character3, character3_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("Ah nevermind, I forgot that MrABOKADO uploads twice a week!")
    if lang == "rus":
        await text_animate("Хотя стоп, я забыл, что MrABOKADO выкладывает\nдважды в неделю!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    save.chapter2complete = True
                    savefile = open("save.py", "w")
                    savefile.write(f"lang = '{lang}'\nchapter0complete = True\nchapter1complete = True\nchapter2complete = {chapter3complete}\nchapter3complete = False\nchapter4complete = False\n\nidealfriend = {ideal_friend}\niconsofrussia = {icons_of_russia}\nmyhero = {my_hero}\nmyhometown = {my_hometown_icon}\nnervesburned = {nerves_burned}\ndiedbyignoring = {died_by_ignoring}\ngpomc = {gpomc}\ncompleted0 = {completed_not}")
                    pygame.mixer.stop()
                    if lang == "eng":
                        scr.blit(savebg, loadbg_rect)
                    if lang == "rus":
                        scr.blit(savebgr, loadbgr_rect)
                    pygame.display.update()
                    time.sleep(1)
                    await move_to_chapter()

async def dialog_3_0():
    nouvelle_avokado.play(-1)
    nouvelle_avokado.set_volume(0.25)
    hello3.play()
    scr.blit(bg3, bg3_rect)
    scr.blit(character7, character7_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("Hi everyone! Today I'll tell you about the Pipe Plant\nin Volzhsky.")
    if lang == "rus":
        await text_animate("Всем привет! Сегодня я расскажу про Волжский\nТрубный завод.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_3_1()

async def dialog_3_1():
    global text_speed
    council.play()
    scr.blit(build, build_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("August 25, 1965 - The Supreme Council of the National Economy\nof the USSR issues an order on the construction of a pipe and\nelectric welding workshop in the Volga region for the production\nof large-diameter welded pipes.")
    if lang == "rus":
        await text_animate("25 августа 1965 г. - Высший совет народного хозяйства СССР\nиздает приказ о строительстве в Поволжье трубоэлектросва-\nрочного цеха по производству сварных труб большого диаметра.")
    pygame.display.update()
    text_speed = 0
    scr.blit(bg3, bg3_rect)
    scr.blit(character7, character7_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("August 25, 1965 - The Supreme Council of the National Economy\nof the USSR issues an order on the construction of a pipe and\nelectric welding workshop in the Volga region for the production\nof large-diameter welded pipes.")
    if lang == "rus":
        await text_animate("25 августа 1965 г. - Высший совет народного хозяйства СССР\nиздает приказ о строительстве в Поволжье трубоэлектросва-\nрочного цеха по производству сварных труб большого диаметра.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_3_2()

async def dialog_3_2():
    global text_speed
    text_speed = 50
    october.play()
    scr.blit(bg3, bg3_rect)
    scr.blit(character8, character8_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("October 29, 1969 - The first large diameter pipe (1020 mm)\nwas welded.")
    if lang == "rus":
        await text_animate("29 октября 1969 г. была сварена первая труба большого\nдиаметра (1020 мм).")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_3_3()

async def dialog_3_3():
    february.play()
    scr.blit(bg3, bg3_rect)
    scr.blit(character7, character7_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("February 27, 1970 - The State Commission commissioned\nthe first stage of the complex.")
    if lang == "rus":
        await text_animate("27 февраля 1970 г. - Государственная комиссия ввела в\nэксплуатацию первую очередь комплекса.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_3_4()

async def dialog_3_4():
    became.play()
    scr.blit(vtz, vtz_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("This date became the birthday of the Volga Pipe Plant.")
    if lang == "rus":
        await text_animate("Эта дата и стала рождения Волжского Трубного завода.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_3_5()

async def dialog_3_5():
    bye2.play()
    scr.blit(bg3, bg3_rect)
    scr.blit(character8, character8_rect)
    scr.blit(left, left_rect)
    scr.blit(mravokado, timur_rect)
    if lang == "eng":
        await text_animate("That's all, goodbye!")
    if lang == "rus":
        await text_animate("На этом всё, пока!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    await dialog_3_6()

async def dialog_3_6():
    shorttoo.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character1, character1_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("And this one is short too.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Это тоже короткое.")
    pygame.display.update()
    time.sleep(2)
    nouvelle_avokado.stop()
    ringtone.play(-1)
    time.sleep(1)
    timurcalls.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character3, character3_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Aw dang it! Timur calls me!")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Вот блин! Тимур звонит!")
    pygame.display.update()
    scr.blit(phone, phone_rect)
    answer_button.draw(scr)
    decline_button.draw(scr)
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if answer_button.draw(scr):
                    await dialog_3_7()
                if decline_button.draw(scr):
                    await wrong1()

async def wrong1():
    ringtone.stop()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    if lang == "eng":
        await text_animate("You declined the call.")
    if lang == "rus":
        await text_animate("Вы отложили трубку.")
    pygame.display.update()
    time.sleep(2)
    ringtone.play()
    again.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character3, character3_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Again!!")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Опять!!")
    pygame.display.update()
    scr.blit(phone, phone_rect)
    answer_button.draw(scr)
    decline_button.draw(scr)
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if decline_button.draw(scr):
                    await wrong2()
                if answer_button.draw(scr):
                    await dialog_3_7()

async def wrong2():
    ringtone.stop()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    if lang == "eng":
        await text_animate("You declined the call.")
    if lang == "rus":
        await text_animate("Вы отложили трубку.")
    pygame.display.update()
    time.sleep(2)
    ringtone.play(-1)
    onemore.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character3, character3_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("If he'll call me one more time, I'm gonna ignore it.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Если он ещё раз мне позвонит, я на него забью.")
    pygame.display.update()
    scr.blit(phone, phone_rect)
    answer_button.draw(scr)
    decline_button.draw(scr)
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if decline_button.draw(scr):
                    await wrong3()
                if answer_button.draw(scr):
                    await dialog_3_7()

async def wrong3():
    ringtone.stop()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    if lang == "eng":
        await text_animate("You declined the call.")
    if lang == "rus":
        await text_animate("Вы отложили трубку.")
    pygame.display.update()
    time.sleep(2)
    ringtone.play(-1)
    imdone.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(left, left_rect)
    scr.blit(phone, phone_rect)
    answer_button.draw(scr)
    decline_button.draw(scr)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("That's it, I'm done.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Ну всё, с меня хватит.")
    pygame.display.update()
    chapter0complete = False
    chapter1complete = False
    chapter2complete = False
    chapter3complete = False
    chapter4complete = False
    savefile = open("save.py", "w")
    savefile.write(f"lang = '{lang}'\nchapter0complete = {chapter0complete}\nchapter1complete = {chapter1complete}\nchapter2complete = {chapter2complete}\nchapter3complete = {chapter3complete}\nchapter4complete = {chapter4complete}\n\nidealfriend = {ideal_friend}\niconsofrussia = {icons_of_russia}\nmyhero = {my_hero}\nmyhometown = {my_hometown_icon}\nnervesburned = {nerves_burned}\ndiedbyignoring = {died_by_ignoring}\ngpomc = {gpomc}\ncompleted0 = {completed_not}")
    savefile.close()
    time.sleep(1)
    menu_theme.play(-1)
    await menu()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()

async def dialog_3_7():
    accept.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Hello?")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Ало?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    save.chapter3complete = True
                    savefile = open("save.py", "w")
                    savefile.write(f"lang = '{lang}'\nchapter0complete = True\nchapter1complete = True\nchapter2complete = True\nchapter3complete = {chapter3complete}\nchapter4complete = False\n\nidealfriend = {ideal_friend}\niconsofrussia = {icons_of_russia}\nmyhero = {my_hero}\nmyhometown = {my_hometown_icon}\nnervesburned = {nerves_burned}\ndiedbyignoring = {died_by_ignoring}\ngpomc = {gpomc}\ncompleted0 = {completed_not}")
                    pygame.mixer.stop()
                    if lang == "eng":
                        scr.blit(savebg, loadbg_rect)
                    if lang == "rus":
                        scr.blit(savebgr, loadbgr_rect)
                    pygame.display.update()
                    time.sleep(1)
                    await move_to_chapter()

async def dialog_4_0():
    nouvelle4.play(-1)
    whatsup.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("What's up, Timur! Remember we talked about the icons of Russia?")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Привет, Тимур! Помнишь, мы говорили про символы России?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_1()

async def dialog_4_1():
    kindof.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Kind of... Yes.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Ну... да.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_2()

async def dialog_4_2():
    among.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("There are also people among them. For example,\nwho can you name?")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Среди них также есть и люди. К примеру, кого ты\nможешь назвать?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_3()

async def dialog_4_3():
    putinv.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Vladimir Putin!")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Владимир Путин!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_4()

async def dialog_4_4():
    obvious.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Captain Obvious has joined the chat. Almost every russian\nperson respects him.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Капитан Очевидность вошел в чат. Почти каждый русский\nчеловек его уважает.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_5()

async def dialog_4_5():
    doyouknow.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("And who do you know?")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("А ты кого знаешь?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_6()

async def dialog_4_6():
    vladimir.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("I know Vladimir Lenin. Thanks to him, Soviet Union was created.")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Я знаю Владимира Ленина. Благодаря нему появился\nСоветский Союз.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_7()

async def dialog_4_7():
    stalin.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("And I know Iosif Stalin! Thanks to him, Soviet Union\nwon the Great Patriotic War.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("А я знаю Иосифа Сталина! Благодаря нему, Советский\nCоюз победил в Великой отечественной войне.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_8()

async def dialog_4_8():
    notice.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("We are overtalking about presidents, don't you notice?")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Что-то мы про президентов разговорились, не заметил?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_9()

async def dialog_4_9():
    nutcrack.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Yeah, let's talk about other people. What about Peter\nChaikovsky with his Nutcracker?")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Да, давай про других. Что насчет Петра Чайковского\nс его Щелкунчиком?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_10()

async def dialog_4_10():
    space.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Not too bad. Or Yury Gagarin, who flew to space!")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Тоже неплохо. Или Юрий Гагарин, который полетел в космос!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_11()

async def dialog_4_11():
    michael.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Or maybe... Michael Gorbachev!")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Или же... Михаил Горбачев!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_12()

async def dialog_4_12():
    somuch.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("I hate him so much for THE HYPER INFLATION!!!")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Я его тааак ненавижу за гиперинфляцию!!")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_13()

async def dialog_4_13():
    faulty.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("Actually, this is Eltsin's fault, not Gorbachev's.")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Вообще-то это вина Ельцина, а не Горбачёва.")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_14()

async def dialog_4_14():
    somethingelse.play()
    scr.blit(sergey_room, (0,0))
    scr.blit(character2, character2_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(sergey, timur_rect)
        await text_animate("Got it. Maybe, talk about something else?")
    if lang == "rus":
        scr.blit(sergeyr, timur_rect)
        await text_animate("Понятно. Может, еще о чем-нибудь поговорим?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                # Вызовите функцию on_mouse_button_down()
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.pause()
                    await pause()
                if event.key == pygame.K_SPACE:
                    await dialog_4_15()

async def dialog_4_15():
    primer.play()
    scr.blit(timur_room, timur_room_rect)
    scr.blit(character0, character0_rect)
    scr.blit(left, left_rect)
    if lang == "eng":
        scr.blit(timur, timur_rect)
        await text_animate("For example?")
    if lang == "rus":
        scr.blit(timurr, timur_rect)
        await text_animate("Например?")
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                    save.chapter4complete = True
                    savefile = open("save.py", "w")
                    savefile.write(f"lang = '{lang}'\nchapter0complete = True\nchapter1complete = True\nchapter2complete = True\nchapter3complete = True\nchapter4complete = {chapter4complete}\n\nidealfriend = {ideal_friend}\niconsofrussia = {icons_of_russia}\nmyhero = {my_hero}\nmyhometown = {my_hometown_icon}\nnervesburned = {nerves_burned}\ndiedbyignoring = {died_by_ignoring}\ngpomc = {gpomc}\ncompleted0 = {completed_not}")
                    pygame.mixer.stop()
                    if lang == "eng":
                        scr.blit(savebg, loadbg_rect)
                    if lang == "rus":
                        scr.blit(savebgr, loadbgr_rect)
                    pygame.display.update()
                    time.sleep(1)
                    creds_theme.play()
                    await creds()

async def creds():
    if lang == "eng":
        credit_list = ["Script Creators:", "Бентир", "MrABOKADO", "stickyanims_", "", "Soundproducer:", "Бентир", "", "Voices:", "stickyanims_ - Sergey", "Бентир - Timur", "MrABOKADO - himself", "", "Programmer:", "stickyanims_", '', "Artists:", "stickyanims_", "Бентир", '', "Music Composer:", "stickyanims_", '', "Original projects were checked out and", "corrected by Gavrilova N. A.", "", "Special thanks to:", "a regional competition «My Way»", "for letting us to promote this game;", "", "Stack Overflow and Reddit for helping", "us with scripts;", "", "and you for playing! See you later!", "", "Sticky Devs, 2024, 2025", "Sticky Animations, 2024, 2025"]
    else:
        credit_list = ["Сценарий:", "Бентир", "MrABOKADO", "stickyanims_", "", "Звукопродюсер:", "Бентир", "", "Голоса:", "stickyanims_ - Sergey", "Бентир - Timur", "MrABOKADO - himself", "", "Программист:", "stickyanims_", '', "Художники:", "stickyanims_", "Бентир", '', "Композитор:", "stickyanims_", '', "Оригинальные проекты были рассмотрены", "и исправлены Гавриловой Н. А.", "", "Особые благодарности:", "региональному конкурсу «Мой путь»", "за позволение провинуть игру;", "", "Stack Overflow и Reddit за помощь", "в скриптах;", "", "и тебе за игру! Увидимся позже!", "", "Sticky Devs, 2024, 2025", "Sticky Animations, 2024, 2025"]

    texts = []
    for i, line in enumerate(credit_list):
        s = f2.render(line, 1, (255,255,255))
        r = s.get_rect(centerx=screen_r.centerx, y=screen_r.bottom + i * 25)
        texts.append((r, s))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()

        scr.fill((0,0,0))

        for r, s in texts:
            r.move_ip(0, -2)
            scr.blit(s, r)
        if not screen_r.collidelistall([r for (r, _) in texts]):
            global alpha, fade_speed, fade_out, clock
            while fade_out:
                alpha += fade_speed
                splash.set_alpha(alpha)
                scr.blit(splash, splash_rect)
                if alpha >= 255:
                    fade_out = False
                    break
                pygame.display.flip()
                clock.tick(60)

            time.sleep(3)
            while not fade_out:
                alpha -= fade_speed
                splash.set_alpha(alpha)
                scr.fill((0,0,0))
                scr.blit(splash, (0, 0))
                if alpha <= 0:
                    fade_out = True
                    devmode = pywintypes.DEVMODEType()
                    devmode.PelsWidth = monitor.width
                    devmode.PelsHeight = monitor.height
                    devmode.Fields = win32con.DM_PELSWIDTH | win32con.DM_PELSHEIGHT
                    win32api.ChangeDisplaySettings(devmode, 0)
                    quit()
                pygame.display.flip()
                clock.tick(60)

        pygame.display.flip()
        clock.tick(60)

async def intro_sequence():
    global alpha, fade_speed, fade_out, clock

    while fade_out:
        alpha += fade_speed
        intro.set_alpha(alpha)
        scr.fill((255,255,255))
        scr.blit(intro, intro_rect)
        if alpha >= 255:
            fade_out = False
            break
        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)
    time.sleep(3)
    while not fade_out:
        alpha -= fade_speed
        intro.set_alpha(alpha)
        if lang == "eng":
            scr.blit(bg, bg_rect)
            scr.blit(playe_surface, (playe_rect.x, playe_rect.y))
            scr.blit(settings_surface, (settings_rect.x, settings_rect.y))
            scr.blit(exit_surface, (exit_rect.x, exit_rect.y))
            scr.blit(load_surface, (load_rect.x, load_rect.y))
            scr.blit(achieve_surface, (achieve_rect.x, achieve_rect.y))

        if lang == "rus":
            scr.blit(bgr, bgr_rect)
            scr.blit(playr_surface, (playr_rect.x, playr_rect.y))
            scr.blit(settingsr_surface, (settingsr_rect.x, settingsr_rect.y))
            scr.blit(exitr_surface, (exitr_rect.x, exitr_rect.y))
            scr.blit(loadr_surface, (loadr_rect.x, loadr_rect.y))
            scr.blit(achiever_surface, (achiever_rect.x, achiever_rect.y))
        scr.blit(intro, intro_rect)
        if alpha <= 0:
            fade_out = True
            menu_theme.play(-1)
            await menu()
        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)

try:
    isplash.play()
except NameError:
    error()
asyncio.run(intro_sequence())
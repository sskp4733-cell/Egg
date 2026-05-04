import pygame
import sys

# ၁။ Pygame ကို စတင်ပြင်ဆင်ခြင်း
pygame.init()

# Screen Size သတ်မှတ်ခြင်း
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Egg Surprise")

# ကာလာများ
GRAY = (100, 100, 100) # ခဲရောင်
WHITE = (255, 255, 255)

# ၂။ ပုံများ ဆွဲတင်ခြင်း (ပုံဖိုင်နာမည်များ မှန်ကန်ပါစေ)
try:
    egg_img = pygame.image.load('egg.png') # ကြက်ဥပုံ
    cracked_img = pygame.image.load('egg_cracked.png') # ကြက်ဥကွဲပုံ
    inside_img = pygame.image.load('inside.jpg') # အထဲက ပေါ်လာမယ့်ပုံ
    
    # ပုံအရွယ်အစား ညှိခြင်း
    egg_img = pygame.transform.scale(egg_img, (200, 250))
    cracked_img = pygame.transform.scale(cracked_img, (200, 250))
    inside_img = pygame.transform.scale(inside_img, (180, 230))
except:
    print("Error: ပုံဖိုင်တွေကို ရှာမတွေ့ပါ။ ဖိုင်နာမည် မှန်မမှန် စစ်ပေးပါ။")
    sys.exit()

# စာသားအတွက် Font
font = pygame.font.SysFont("Arial", 25)

# Variable များ
click_count = 0
egg_rect = egg_img.get_rect(center=(WIDTH//2, HEIGHT//2))
is_broken = False

# ၃။ Game Loop (အလုပ်လုပ်ပုံ အဓိကအပိုင်း)
while True:
    screen.fill(GRAY) # နောက်ခံ ခဲရောင်

    # စာသားပြသခြင်း
    text = font.render("Please tap the egg 3 times", True, WHITE)
    screen.blit(text, (WIDTH//2 - 130, 50))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        # Mouse သို့မဟုတ် Screen ကို နှိပ်လိုက်ရင်
        if event.type == pygame.MOUSEBUTTONDOWN and not is_broken:
            if egg_rect.collidepoint(event.pos):
                click_count += 1
                if click_count >= 3:
                    is_broken = True

    # ၄။ ပုံများ ပြသခြင်း Logic
    if not is_broken:
        screen.blit(egg_img, egg_rect)
    else:
        # ကြက်ဥကွဲသွားရင် အထဲကပုံအရင်ပြပြီး အပေါ်က ကြက်ဥကွဲပုံကို တင်ပြမယ်
        screen.blit(inside_img, (WIDTH//2 - 90, HEIGHT//2 - 115))
        screen.blit(cracked_img, egg_rect)

    pygame.display.update()

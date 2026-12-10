
from machine import Pin, PWM
from neopixel import NeoPixel
from time import sleep, ticks_ms, ticks_diff
import random

# Player 1 takkar
GreenP1_takki = Pin(15, Pin.IN, Pin.PULL_UP)
YellowP1_takki = Pin(17, Pin.IN, Pin.PULL_UP)
BlueP1_takki = Pin(8, Pin.IN, Pin.PULL_UP)
RedP1_takki = Pin(46, Pin.IN, Pin.PULL_UP)

GreenP1_led = Pin(16, Pin.OUT)
YellowP1_led = Pin(18, Pin.OUT)
BlueP1_led = Pin(3, Pin.OUT)
RedP1_led = Pin(9, Pin.OUT)

# Player 2 takkar
GreenP2 = Pin(1, Pin.IN, Pin.PULL_UP)
YellowP2 = Pin(42, Pin.IN, Pin.PULL_UP)
BlueP2 = Pin(40, Pin.IN, Pin.PULL_UP)
RedP2 = Pin(38, Pin.IN, Pin.PULL_UP)

GreenP2_led = Pin(2, Pin.OUT)
YellowP2_led = Pin(41, Pin.OUT)
BlueP2_led = Pin(39, Pin.OUT)
RedP2_led = Pin(37, Pin.OUT)

# Segulskynjarar
p1_segull = Pin(13, Pin.IN, Pin.PULL_UP)
p2_segull = Pin(36, Pin.IN, Pin.PULL_UP)

# NeoPixel ljós
bomb_led = NeoPixel(Pin(11), 18)
led1 = NeoPixel(Pin(6), 18)
led2 = NeoPixel(Pin(7), 18)

# Slökkva á öllum NeoPixel ljósum
led1.fill((0, 0, 0))
led2.fill((0, 0, 0))
bomb_led.fill((0, 0, 0))

led1.write()
led2.write()
bomb_led.write()

# Hljóð
hljod = PWM(Pin(45), 20000)
hljod.duty(0)

# Listar af tökkum
P1_takkar = [
    GreenP1_takki,
    YellowP1_takki,
    BlueP1_takki,
    RedP1_takki
]

P2_takkar = [
    GreenP2,
    YellowP2,
    BlueP2,
    RedP2
]

# Listar af ljósum
P1_led = [
    GreenP1_led,
    YellowP1_led,
    BlueP1_led,
    RedP1_led
]

P2_led = [
    GreenP2_led,
    YellowP2_led,
    BlueP2_led,
    RedP2_led
]

# Slökkva á öllum takkaljósum
for pin in P1_led + P2_led:
    pin.value(0)

# Jólalitir
vinnings_litir = [
    (60, 0, 0),       # Rauður
    (0, 60, 0),       # Grænn
    (0, 0, 60),       # Blár
    (60, 40, 0),      # Gulur
    (50, 50, 50)      # Hvítur
]


# Sigurhljóð
def sigurhljod():
    hljod.duty(512)

    hljod.freq(523)
    sleep(0.15)

    hljod.freq(659)
    sleep(0.15)

    hljod.freq(784)
    sleep(0.15)

    hljod.freq(1047)
    sleep(0.35)

    hljod.duty(0)


# Upphafsstillingar
level = 1
player = 0

ready1 = False
ready2 = False

print("Báðir leikmenn ýti á græna takkann til að byrja")

# Kveikja á grænu ljósunum
GreenP1_led.value(1)
GreenP2_led.value(1)

# Báðir leikmenn þurfa að vera tilbúnir
while not ready1 or not ready2:

    if GreenP1_takki.value() == 0 and not ready1:
        ready1 = True
        print("Leikmaður 1 er tilbúinn")
        GreenP1_led.value(0)

    if GreenP2.value() == 0 and not ready2:
        ready2 = True
        print("Leikmaður 2 er tilbúinn")
        GreenP2_led.value(0)

    sleep(0.05)

# Bíða þar til tökkunum er sleppt
while GreenP1_takki.value() == 0 or GreenP2.value() == 0:
    sleep(0.01)

# Upphafslag
hljod.duty(512)

hljod.freq(500)
sleep(0.2)

hljod.freq(700)
sleep(0.2)

hljod.freq(800)
sleep(0.2)

hljod.freq(900)
sleep(0.4)

hljod.duty(0)

print("Leikurinn byrjar!")


# Aðalleikur
while True:

    sleep(0.1)

    sequence = []

    for i in range(level):
        sequence.append(random.randint(0, 3))

    if player == 0:
        print("Leikmaður 1 á að spila")
        takkar = P1_takkar
        ljós = P1_led
    else:
        print("Leikmaður 2 á að spila")
        takkar = P2_takkar
        ljós = P2_led

    print("Mundu ljósarununa!")

    # Sýna ljósarununa
    for light in sequence:

        for pin in P1_led + P2_led:
            pin.value(0)

        ljós[light].value(1)

        hljod.freq(500 + light * 200)
        hljod.duty(500)

        sleep(0.5)

        hljod.duty(0)
        ljós[light].value(0)

        sleep(0.3)

    print("Nú er komið að þér!")

    rett = True

    # Leikmaður ýtir á rétta takka
    for expected in sequence:

        yttur = -1
        start_time = ticks_ms()
        last_tick = 0

        while yttur == -1:

            elapsed = ticks_diff(ticks_ms(), start_time)

            if elapsed > 3000:
                rett = False
                print("Tíminn rann út!")
                break

            if elapsed < 1000:
                tick_interval = 1000
            elif elapsed < 2000:
                tick_interval = 500
            else:
                tick_interval = 150

            # Tikkhljóð þegar tíminn er að renna út
            if elapsed - last_tick >= tick_interval:

                hljod.freq(900)
                hljod.duty(512)

                sleep(0.05)

                hljod.duty(0)

                last_tick = elapsed

            # Athuga takkana
            for i in range(4):

                if takkar[i].value() == 0:
                    yttur = i
                    break

        if rett == False:
            break

        # Hljóð þegar ýtt er á takka
        hljod.freq(700 + yttur * 200)
        hljod.duty(512)

        ljós[yttur].value(1)

        sleep(0.2)

        hljod.duty(0)
        ljós[yttur].value(0)

        if yttur != expected:
            rett = False
            print("Rangur takki!")
            break

        # Bíða þar til takkanum er sleppt
        while takkar[yttur].value() == 0:
            sleep(0.01)

    # Ef leikmaður svaraði rétt
    if rett:

        print("Rétt! Bomban fer áfram!")

        level = level + 1
        player = 1 - player

    # Ef leikmaður tapaði
    else:

        print("BOMBA! Þú tapaðir!")

        # Finna ljós þess sem tapaði
        if player == 0:
            loser_leds = P1_led
        else:
            loser_leds = P2_led

        # Slökkva á öllum takkaljósum
        for pin in P1_led + P2_led:
            pin.value(0)

        # Hratt tikk fyrir sprenginguna
        for i in range(10):

            hljod.freq(1000)
            hljod.duty(512)

            bomb_led.fill((30, 0, 0))
            bomb_led.write()

            sleep(0.1)

            hljod.duty(0)

            bomb_led.fill((0, 0, 0))
            bomb_led.write()

            sleep(0.1)

        # Sprenging með ljósum þess sem tapaði
        hljod.freq(150)
        hljod.duty(512)

        for i in range(5):

            for pin in loser_leds:
                pin.value(1)

            led1.fill((60, 0, 0))
            led2.fill((60, 0, 0))
            bomb_led.fill((60, 0, 0))

            led1.write()
            led2.write()
            bomb_led.write()

            sleep(0.3)

            for pin in loser_leds:
                pin.value(0)

            led1.fill((0, 0, 0))
            led2.fill((0, 0, 0))
            bomb_led.fill((0, 0, 0))

            led1.write()
            led2.write()
            bomb_led.write()

            sleep(0.3)

        hljod.duty(0)

        # Endurstilla leikinn
        level = 1
        player = 0

        ready1 = False
        ready2 = False

        print("Báðir leikmenn ýti á græna takkann þegar þeir eru tilbúnir!")

        # Kveikja á grænu ljósunum þar til hvor leikmaður er tilbúinn
        GreenP1_led.value(1)
        GreenP2_led.value(1)

        # Slökkva á ljósum þess sem tapaði
        for pin in loser_leds:
            pin.value(0)

        # Segulskynjarar spila sigurhljóð einu sinni
        p1_fundid = False
        p2_fundid = False

        # Bíða eftir að báðir leikmenn verði tilbúnir
        while not ready1 or not ready2:

            # Athuga segulskynjara leikmanns 1
            if p1_segull.value() == 0 and not p1_fundid:
                print("Leikmaður 1 vann!")
                sigurhljod()
                p1_fundid = True

            if p1_segull.value() == 1:
                p1_fundid = False

            # Athuga segulskynjara leikmanns 2
            if p2_segull.value() == 0 and not p2_fundid:
                print("Leikmaður 2 vann!")
                sigurhljod()
                p2_fundid = True

            if p2_segull.value() == 1:
                p2_fundid = False

            # Leikmaður 1 fær ljós þegar segull 1 greinist
            if p1_segull.value() == 0:
                for pin in P1_led[1:]:
                    pin.value(random.randint(0, 1))
            else:
                for pin in P1_led[1:]:
                    pin.value(0)

            # Leikmaður 2 fær ljós þegar segull 2 greinist
            if p2_segull.value() == 0:
                for pin in P2_led[1:]:
                    pin.value(random.randint(0, 1))
            else:
                for pin in P2_led[1:]:
                    pin.value(0)

            # NeoPixel ljós kvikna ef annar segullinn greinist
            if p1_segull.value() == 0 or p2_segull.value() == 0:

                for i in range(18):
                    led1[i] = random.choice(vinnings_litir)
                    led2[i] = random.choice(vinnings_litir)
                    bomb_led[i] = random.choice(vinnings_litir)

                led1.write()
                led2.write()
                bomb_led.write()

            else:

                led1.fill((0, 0, 0))
                led2.fill((0, 0, 0))
                bomb_led.fill((0, 0, 0))

                led1.write()
                led2.write()
                bomb_led.write()

            # Athuga hvort leikmaður 1 sé tilbúinn
            if GreenP1_takki.value() == 0 and not ready1:

                ready1 = True
                print("Leikmaður 1 er tilbúinn")
                GreenP1_led.value(0)

            # Athuga hvort leikmaður 2 sé tilbúinn
            if GreenP2.value() == 0 and not ready2:

                ready2 = True
                print("Leikmaður 2 er tilbúinn")
                GreenP2_led.value(0)

            sleep(0.15)

        # Slökkva á öllum ljósum eftir biðina
        for pin in P1_led + P2_led:
            pin.value(0)

        led1.fill((0, 0, 0))
        led2.fill((0, 0, 0))
        bomb_led.fill((0, 0, 0))

        led1.write()
        led2.write()
        bomb_led.write()

        # Bíða þar til báðum grænu tökkunum er sleppt
        while GreenP1_takki.value() == 0 or GreenP2.value() == 0:
            sleep(0.01)

        # Lag þegar nýr leikur byrjar
        hljod.duty(512)

        hljod.freq(223)
        sleep(0.5)

        hljod.freq(1047)
        sleep(1)

        hljod.duty(0)

        print("Nýr leikur byrjar")

        sleep(0.5)

import telebot
import time
import random
import os

# =========== ÁREA DE CONFIGURAÇÃO ===========
TOKEN = "8448107136:AAGBXnk5ggljEf65dFSLzGkmVpbmcUYlK-A" # Token do @juliasantosgerentebot
CHAT_ID = "-1003087777283" # ID do grupo "Julia Santo - prévias"
INTERVALO_ENTRE_POSTS_EM_MINUTOS = 60 # RITMO NORMAL: 1 POST POR HORA

# ATUALIZAÇÃO: Adicionamos a chave "tipo" para diferenciar foto de vídeo
posts = [
    # Post 1
    {"tipo": "video", "legenda": "O vídeo que meu ex me proibiu de postar.\nAzar o dele, sorte a sua.\nClica embaixo. 👇", "midia": "BAACAgEAAxkBAAMCaM2HktniiIky0a9Z1mrE3RyDxmcAAqoGAALgTGhGUy-Dbd9LuJU2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 2
    {"tipo": "foto", "legenda": "Isso aqui é ilegal em 3 países.\nClica pra descobrir o motivo. 😏👇", "midia": "AgACAgEAAxkBAAMDaM2HkpcbpXZWnIvnuo6iIQABmDW3AAK3C2sb4ExoRsS7r4w__-X4AQADAgADeQADNgQ", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 3
    {"tipo": "video", "legenda": "Aposto que você não dura 30 segundos assistindo o resto.\nMe prova o contrário. 🔥", "midia": "BAACAgEAAxkBAAMEaM2HkihAZmjZL_4FN8IeG0DIfWYAAqsGAALgTGhGAzKvg_XLvbM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 4
    {"tipo": "video", "legenda": "Imagina que essa foto tem som. \nO áudio completo tá te esperando no VIP. \n🤫👇", "midia": "BAACAgEAAxkBAAMFaM2HkmqH6lmriQ8oWegOG1wYkOcAAqwGAALgTGhGBlBE8PqrE_E2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 5
    {"tipo": "foto", "legenda": "98% dos caras não têm coragem de ver o final desse vídeo. \nE você? Clica aí. 👇", "midia": "AgACAgEAAxkBAAMGaM2HkpwZihGs5hIyaUZXdh5RGf8AArgLaxvgTGhGDDJ3Sj2_ox4BAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 6
    {"tipo": "foto", "legenda": "Sem filtro, sem roteiro, só eu e a câmera. \nO resultado completo tá no botão. 😈", "midia": "AgACAgEAAxkBAAMHaM2Hkhpd_OAlGcCbyVxoA99z-yYAArkLaxvgTGhGbbmI9e-SAzQBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 7
    {"tipo": "foto", "legenda": "Um gostinho do que acontece quando eu acho que ninguém tá olhando... \nO resto é proibido. 👇", "midia": "AgACAgEAAxkBAAMIaM2Hkh2-fa_h6cN6UwuCeVY2FIIAAroLaxvgTGhG_Jyhid0JViUBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 8
    {"tipo": "foto", "legenda": "Isso é um convite. \nOnde a gente vai terminar a noite depende do seu clique. \n🔥👇", "midia": "AgACAgEAAxkBAAMJaM2HklWB9GeMmceDMEd8qJoZY1gAArsLaxvgTGhGZfsW2KbFvesBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 9
    {"tipo": "foto", "legenda": "Me pediram pra não postar isso. \nTarde demais. \nClica antes que eu me arrependa. 💣", "midia": "AgACAgEAAxkBAAMKaM2Hkr8zXFbIJHnHTDF258RrJSkAArwLaxvgTGhGt7oUgo-g4vsBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 10
    {"tipo": "foto", "legenda": "Se essa foto te incomodou, nem sonhe em clicar no botão. \n🔞👇", "midia": "AgACAgEAAxkBAAMLaM2HkifrW1I3oQrociNMJi0kuv8AAr0LaxvgTGhG0fMsZywKgKABAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 11
    {"tipo": "foto", "legenda": "Minha DM lotou depois que postei isso nos stories por 5 minutos. \nAgora tá aqui pra sempre. \n👇", "midia": "AgACAgEAAxkBAAMMaM2HlNHVVvIH3A_BSfuAGZ51fZEAAr4LaxvgTGhGVlzhPapZqWwBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 12
    {"tipo": "foto", "legenda": "O que acontece nos bastidores, geralmente fica nos bastidores. \nHoje não. 🔥", "midia": "AgACAgEAAxkBAAMNaM2HlI3gS0-YCp-qohez9ZHfm-8AAr8LaxvgTGhGxf9xmAKckBEBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 13
    {"tipo": "foto", "legenda": "Tô te esperando no VIP pra gente terminar o que essa foto começou. \n😏👇", "midia": "AgACAgEAAxkBAAMOaM2HlNae8UYPL2e5hUCOzNeB6OUAAsALaxvgTGhGNxcagpnqnIcBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 14
    {"tipo": "foto", "legenda": "Alerta: o conteúdo no botão abaixo vicia. \nNão diga que não avisei. \n😈👇", "midia": "AgACAgEAAxkBAAMPaM2HlDWwCV6ZxOeSkCkImPTVLE4AAsELaxvgTGhGi7sh6OoVLFoBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 15
    {"tipo": "foto", "legenda": "A diferença entre a prévia e o vídeo completo é a mesma entre um beijo e uma foda. \nClica pra entender. 💦", "midia": "AgACAgEAAxkBAAMQaM2HlAABud554AQHE0u2HessxjFlAALCC2sb4ExoRgTnVJUydQ3VAQADAgADeQADNgQ", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 16
    {"tipo": "foto", "legenda": "Mandei isso pro cara errado sem querer. \nAgora vou mandar pra pessoa certa: você. \n👇", "midia": "AgACAgEAAxkBAAMRaM2HlDcr0mApWGUQ6A2DuQ_CemcAAsMLaxvgTGhGRIq-U7uysV8BAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 17
    {"tipo": "foto", "legenda": "A definição de 'proibido para menores'. \nSe você for maior, o botão é todo seu. \n🔞👇", "midia": "AgACAgEAAxkBAAMSaM2HlBSF-aW1c9pV32DdWNUhLIMAAsQLaxvgTGhGQrNityZMO_kBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 18
    {"tipo": "foto", "legenda": "Tem coisas que eu só faço pra quem paga. \nIsso é uma delas. 🔥", "midia": "AgACAgEAAxkBAAMTaM2HlCBWc2xUNhGATYaCV4AcRDsAAsULaxvgTGhG9wSV47ZuYOcBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 19
    {"tipo": "foto", "legenda": "Um segredo entre eu, você e quem mais tiver coragem de clicar. \n🤫👇", "midia": "AgACAgEAAxkBAAMUaM2HlCTfUpem1V1RR2RD4j37ZWMAAsYLaxvgTGhGXpnSBv79zXIBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 20
    {"tipo": "foto", "legenda": "Pensa no seu desejo mais sujo. \nProvavelmente tá no vídeo que esse botão abre. 😈👇", "midia": "AgACAgEAAxkBAAMVaM2HlIA4FawkQhXRp03X0f2wga0AAscLaxvgTGhG5yDyQToMsaEBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 21
    {"tipo": "foto", "legenda": "Eu ia descrever o que acontece, \nmas é melhor você ver com os próprios olhos. 💦", "midia": "AgACAgEAAxkBAAMWaM2HlBCcI-fZNg9gVdM_yV2jRGYAAsgLaxvgTGhGzG8Kch6s40EBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 22
    {"tipo": "foto", "legenda": "Isso não é um teste. \nÉ uma armadilha de gemidos. \nClica por sua conta e risco. 💣👇", "midia": "AgACAgEAAxkBAAMXaM2HlAxtAAFsCCvdidETp0nJ2FZSAALJC2sb4ExoRtRUcB8lK9hYAQADAgADeQADNgQ", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 23
    {"tipo": "foto", "legenda": "A versão sem censura que nenhuma plataforma deixaria no ar. \nSó no meu VIP. 👇", "midia": "AgACAgEAAxkBAAMYaM2HlKwifwGGedHP5kQfMHaz-FkAAsoLaxvgTGhGcTKRHnm0EPEBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
    # Post 24
    {"tipo": "foto", "legenda": "Se você acha que já viu de tudo, clica no botão e repense suas certezas. \n🔥", "midia": "AgACAgEAAxkBAAMZaM2HlKR-hau3ma2GZSbZe_I9ZocAAssLaxvgTGhGfEOgQmYYOnQBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/juliasantosvipbot"},
]

if "BOT_TOKEN" in os.environ:
    TOKEN = os.environ["BOT_TOKEN"]

if TOKEN is None:
    print("ERRO CRÍTICO: Token não encontrado. Defina a variável TOKEN ou a variável de ambiente BOT_TOKEN.")
    exit()

bot = telebot.TeleBot(TOKEN)
print(">>> BOT DE PRODUÇÃO INICIADO. Operação 100% interna e à prova de falhas. <<<")

while True:
    try:
        post_aleatorio = random.choice(posts)
        markup = telebot.types.InlineKeyboardMarkup()

        btn = telebot.types.InlineKeyboardButton(text=post_aleatorio["texto_botao"], url=post_aleatorio["link_botao"])
        markup.add(btn)
        
        # ATUALIZAÇÃO: Lógica para escolher a função de envio correta
        if post_aleatorio['tipo'] == 'foto':
            bot.send_photo(CHAT_ID, photo=post_aleatorio['midia'], caption=post_aleatorio['legenda'], reply_markup=markup)
            print(f"FOTO enviada: {post_aleatorio['legenda']}")
        elif post_aleatorio['tipo'] == 'video':
            bot.send_video(CHAT_ID, video=post_aleatorio['midia'], caption=post_aleatorio['legenda'], reply_markup=markup)
            print(f"VÍDEO enviado: {post_aleatorio['legenda']}")
            
        print(f"Próximo post em {INTERVALO_ENTRE_POSTS_EM_MINUTOS} minutos...")
        time.sleep(INTERVALO_ENTRE_POSTS_EM_MINUTOS * 60)
        
    except Exception as e:
        print(f"Ocorreu um erro: {e}. Verificando o file_id: {post_aleatorio.get('midia', 'N/A')}")
        time.sleep(30)
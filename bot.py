import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler, MessageHandler, filters

# Configuración de actividad en consola
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# --- CONFIGURACIÓN ---
TOKEN = '8777632743:AAGeyAV2guTYJ-MynX_CqpHQ_uqw81Kmvm4'
CORREO = 'lispinate@gmail.com'
WHATSAPP_LINK = 'https://wa.me/584120942372'

# --- FUNCIÓN PARA EL MENÚ PRINCIPAL ---
def obtener_markup_principal():
    botones = [
        [InlineKeyboardButton("📍 Destinos & Salidas", callback_data='destinos')],
        [InlineKeyboardButton("📑 Modalidades de Viaje", callback_data='modalidades')],
        [InlineKeyboardButton("💳 Gestión de Pagos", callback_data='pagos')],
        [InlineKeyboardButton("📧 Contacto & Soporte", callback_data='contacto')],
        [InlineKeyboardButton("✅ RESERVAR POR WHATSAPP", url=WHATSAPP_LINK)],
        [InlineKeyboardButton("📸 Experiencia de Usuario", url='https://www.instagram.com/lisgabbp0529')]
    ]
    return InlineKeyboardMarkup(botones)

# --- COMANDO /START ---
async def inicio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    nombre = user.first_name if user else "Aventurero"
    
    # Inicio limpio sin el cuadro, con un estilo más fresco
    texto = (
        f"🌴 **¡Hola, {nombre}! Bienvenido a TuAventourS** 🌊\n"
        "▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
        "Tu puerta de entrada a los mejores paraísos de Venezuela. 🇻🇪\n\n"
        "¿Qué aventura deseas planificar hoy?"
    )
    await update.message.reply_text(texto, reply_markup=obtener_markup_principal(), parse_mode='Markdown')

# --- MANEJO DE LA CONVERSACIÓN (RESPUESTAS NUEVAS) ---
async def manejar_conversacion(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == 'destinos':
        res = (
            "📍 **NUESTROS DESTINOS**\n"
            "▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
            "🗓️ **Sábados:** Chuspa y Chirimena.\n"
            "🗓️ **Domingos:** Morrocoy y Galipán.\n\n"
            "🚩 **Puntos de salida:**\n"
            "• Plaza Venezuela\n"
            "• Gato Negro\n\n"
            "🎒 **¿Qué llevar?**\n"
            "No olvides tu protector solar, hidratación y ¡muchas ganas de disfrutar!"
        )
    elif query.data == 'modalidades':
        res = (
            "📑 **PLANES DE VIAJE**\n"
            "▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
            "✨ **Full Day:** 30$ (Todo incluido)\n"
            "⛺ **Nocturna:** 25$ (Fogata y traslados)\n"
            "💎 **VIP:** 50$ (Atención personalizada)\n"
            "🏢 **Empresarial:** Presupuestos a medida para grupos."
        )
    elif query.data == 'pagos':
        res = (
            "💳 **GESTIÓN DE PAGOS**\n"
            "▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
            "Aceptamos los siguientes métodos:\n"
            "• Pago Móvil 📲\n"
            "• Efectivo 💵\n"
            "• Zelle 💳\n\n"
            "⚠️ *Nota: Las reservas se confirman con el 50% del monto total.*"
        )
    elif query.data == 'contacto':
        res = (
            "📧 **ATENCIÓN AL CLIENTE**\n"
            "▬▬▬▬▬▬▬▬▬▬▬▬▬▬\n"
            f"📩 **Correo:** {CORREO}\n"
            f"📞 **WhatsApp:** {WHATSAPP_LINK}\n\n"
            "⏰ **Horario de atención:**\n"
            "Lunes a Domingo: 8:00 AM - 8:00 PM"
        )
    elif query.data == 'volver':
        await query.message.reply_text(
            "✨ **Menú Principal** ✨\n¿En qué más te puedo ayudar?", 
            reply_markup=obtener_markup_principal(), 
            parse_mode='Markdown'
        )
        return

    # Botones de acción para cada respuesta informativa
    markup_opciones = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Reservar Ahora", url=WHATSAPP_LINK)],
        [InlineKeyboardButton("⬅️ Volver al Menú", callback_data='volver')]
    ])
    
    await query.message.reply_text(res, reply_markup=markup_opciones, parse_mode='Markdown')

# --- INICIO DIRECTO ---
application = ApplicationBuilder().token(TOKEN).build()

application.add_handler(CommandHandler("start", inicio))
application.add_handler(CallbackQueryHandler(manejar_conversacion))
application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), inicio))

print(">>> BOT DE TUAVENTOURS ACTUALIZADO Y ENCENDIDO <<<")
application.run_polling()
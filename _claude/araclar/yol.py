# Ortak yollar: betikler nerede durursa dursun depoyu ve çalışma klasörünü bulur.
# İstenirse ortam değişkenleriyle değiştirilebilir: GAS_DEPO, GAS_IS
import os
ARAC = os.path.dirname(os.path.abspath(__file__))
DEPO = os.environ.get('GAS_DEPO') or os.path.dirname(os.path.dirname(ARAC))
IS = os.environ.get('GAS_IS') or os.path.join(DEPO, '_claude', 'is')
os.makedirs(IS, exist_ok=True)

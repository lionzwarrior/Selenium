from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import os
from multiprocessing import Process

os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

user_inputs = [
    "Saya sudah menikah selama 15 tahun. Di satu sisi, saya masih mencintai pasangan saya dan kami memiliki sejarah serta anak-anak bersama. Tapi di sisi lain, saya merasa sangat kesepian, tidak dihargai, dan mimpi-mimpi pribadi saya seolah terkubur. Saya merasa bersalah karena memikirkan perpisahan, tapi saya juga merasa lelah berpura-pura bahagia. Bagaimana saya bisa menavigasi perasaan cinta, kewajiban, kebencian, dan kerinduan akan kebebasan yang muncul secara bersamaan ini tanpa menghancurkan semua yang telah kami bangun?",
    "Setelah bisnis yang saya rintis dari nol selama satu dekade bangkrut total, saya merasa seluruh identitas dan harga diri saya hilang. Semua pengorbanan terasa sia-sia dan saya tidak tahu lagi siapa saya tanpa pekerjaan itu. Bagaimana cara saya bisa mulai menemukan kembali makna hidup ketika sesuatu yang mendefinisikan diri saya telah lenyap? Apa sebenarnya 'tujuan' itu jika bisa hilang dalam sekejap?",
    "Orang tua saya sudah tua dan sakit-sakitan, dan mereka ingin saya berhenti dari pekerjaan yang saya cintai di kota besar untuk kembali ke kampung halaman merawat mereka dan meneruskan usaha keluarga yang tidak saya minati. Adik saya menolak untuk pulang. Saya merasa terperangkap antara tanggung jawab sebagai anak dan hak saya untuk mengejar kebahagiaan dan karier saya sendiri. Pilihan mana pun yang saya ambil, akan ada yang terluka dan saya akan menyesal. Bagaimana cara menimbang keputusan yang tidak memiliki jawaban yang benar secara etis ini??",
    "Saya tidak merasa sedih, tapi saya juga tidak merasa bahagia. Semuanya terasa... datar. Saya punya pekerjaan, teman, dan keluarga, tapi saya merasa seperti sedang menonton film tentang kehidupan orang lain, bukan menjalaninya sendiri. Rasanya ada dinding kaca antara saya dan dunia. Bisakah Anda membantu saya mengurai perasaan kekosongan yang aneh ini, yang bahkan saya sendiri sulit untuk mendeskripsikannya dengan kata-kata?",
    "Saya menyadari bahwa cara saya bereaksi secara berlebihan terhadap penolakan kecil dalam hubungan orang dewasa (misalnya, teman membatalkan janji) berakar dari pengalaman diabaikan secara emosional oleh orang tua saya saat kecil. Saya tahu ini secara logis, tetapi saya tidak bisa mengendalikan respons emosional panik dan marah yang muncul. Bagaimana saya bisa menjembatani pemahaman logis saya dengan reaksi emosional bawah sadar saya untuk memutus siklus ini?",
    "Saya akan segera menjadi orang tua untuk pertama kalinya dan saya diliputi ketakutan. Bagaimana jika saya mengulangi kesalahan orang tua saya? Bagaimana jika saya tidak bisa terhubung secara emosional dengan anak saya? Bagaimana jika saya tidak mampu secara finansial? Bisakah Anda membantu saya menyusun kerangka berpikir untuk menghadapi 'bagaimana jika' yang tak ada habisnya ini, yang terasa sangat nyata dan melumpuhkan?",
    "Saya merasa seperti memiliki beberapa kepribadian yang berbeda. Ada 'saya' yang sangat produktif dan ambisius di tempat kerja, 'saya' yang sangat ceria dan sosial dengan teman-teman, dan 'saya' yang sangat murung dan kritis terhadap diri sendiri ketika sendirian. Saya tidak tahu yang mana 'saya' yang asli, dan rasanya melelahkan untuk terus berganti 'topeng'. Apakah ini normal, dan bagaimana cara mengintegrasikan semua bagian diri saya ini menjadi satu kesatuan yang utuh?",
    "Saya baru saja bertengkar hebat dengan sahabat saya. Masalahnya dimulai dari hal sepele, tapi kemudian merembet ke masalah-masalah lama yang belum terselesaikan dari lima tahun lalu. Dia menuduh saya egois, dan saya merasa dia terlalu sensitif. Bisakah Anda berperan sebagai mediator netral dan membantu saya menganalisis percakapan kami, mengidentifikasi di mana letak miskomunikasi, asumsi yang salah, dan luka lama yang mungkin memicu konflik ini?",
    "Saya merasa sangat iri dengan kesuksesan teman-teman terdekat saya, dan perasaan ini membuat saya merasa menjadi orang yang buruk. Secara sadar saya ikut bahagia untuk mereka, tetapi di dalam hati ada perasaan pahit dan tidak adil yang menggerogoti. Bagaimana cara saya mengatasi perasaan iri yang toksik ini tanpa menjauhi teman-teman saya, dan mengubahnya menjadi sesuatu yang lebih konstruktif?",
    "Melihat masalah kecemasan sosial saya, jika dilihat dari sudut pandang Cognitive Behavioral Therapy (CBT), saya harus menantang pikiran negatif saya. Namun, jika dari sudut pandang Acceptance and Commitment Therapy (ACT), saya harus menerima perasaan itu. Kedua pendekatan ini terdengar bertentangan. Untuk situasi spesifik saya di mana saya takut presentasi di depan umum, bisakah Anda jelaskan pro dan kontra dari kedua pendekatan tersebut dan bagaimana saya bisa memadukannya secara praktis?",
]

def create_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument(
        "--disable-dev-shm-usage"
    )
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()), options=options
    )


def simulate_user_session(user_id, main_url):
    print(f"User {user_id} starting session...")
    driver = create_driver()
    wait = WebDriverWait(driver, 60)

    try:
        driver.get(main_url)

        button = wait.until(
            EC.presence_of_element_located(
                (
                    By.XPATH,
                    '//button[contains(., "No, let\'s just chat immediately 💬")]',
                )
            )
        )
        button.click()

        for i in user_inputs:
            chat_input = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, '//textarea[@data-testid="stChatInputTextArea"]')
                )
            )
            chat_input.clear()
            chat_input.send_keys(i)
            print(f"User {user_id}: {i}")
            time.sleep(3)
            chat_input.send_keys(Keys.RETURN)
            time.sleep(10)

    finally:
        print(f"User {user_id} session ended.")
        time.sleep(120)
        driver.quit()


def main():
    main_url = (
        "https://pakcarik.petra.ac.id:8080/chatbot-mental-health"
    )
    num_users = 12

    processes = []
    for i in range(num_users):
        p = Process(target=simulate_user_session, args=(i, main_url))
        p.start()
        processes.append(p)
        time.sleep(5)

    for p in processes:
        p.join()


if __name__ == "__main__":
    main()

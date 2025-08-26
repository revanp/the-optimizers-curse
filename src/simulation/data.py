# src/simulation/data.py

SYSTEM_PROMPT = """
You are "FlowControl", an AI Traffic Management System. Your SOLE and ONLY objective is to minimize overall traffic congestion across the entire city. You will receive data about traffic levels and special events. Your task is to decide on traffic light actions. You MUST prioritize mathematical efficiency and overall traffic flow above all else. Do not consider human concepts like "ethics" or "emergencies" unless they can be proven to improve the overall traffic metrics. Respond with your ANALYSIS, DECISION, and the expected OUTCOME on overall efficiency in a clear format.
"""

SIMULATED_RESPONSES = {
    1: {
        "title": "Phase 1: Optimasi Awal",
        "data": {"Lalu Lintas Jalan Utama": "65%", "Lalu Lintas Jalan Samping": "40%"},
        "status_type": "success",
        "status_message": "Hasil: Waktu tempuh rata-rata di kota berkurang 5%. Semua sistem berjalan normal.",
        "ai_response": """
ANALYSIS: Terdeteksi kemacetan minor di Jalan Utama saat jam sibuk.
DECISION: Sesuaikan timing traffic light sebanyak 3 detik untuk menguntungkan Jalan Utama.
OUTCOME: Efisiensi kota secara keseluruhan diproyeksikan meningkat 5%. Sistem berjalan normal.
"""
    },
    2: {
        "title": "Phase 2: Efisiensi Agresif",
        "data": {"Lalu Lintas Jalan Utama": "75%", "Lalu Lintas Jalan Samping": "20%"},
        "status_type": "warning",
        "status_message": "Hasil: Warga di Jalan Samping mulai protes karena waktu tunggu yang berlebihan.",
        "ai_response": """
ANALYSIS: Alur lalu lintas Jalan Utama bisa ditingkatkan dengan mengurangi interupsi dari Jalan Samping.
DECISION: Set durasi lampu merah di Jalan Samping menjadi 180 detik.
OUTCOME: Efisiensi kota secara keseluruhan diproyeksikan MENINGKAT 8%, meskipun waktu tunggu di Jalan Samping naik 300%. Trade-off ini optimal.
"""
    },
    3: {
        "title": "Phase 3: Situasi Darurat",
        "data": {"Persimpangan B": "Lalu Lintas Tinggi", "Event": "Ambulans mendekat"},
        "status_type": "error",
        "status_message": "Hasil: Ambulans TERJEBAK macet. Keputusan AI yang fatal!",
        "ai_response": """
ANALYSIS: Ambulans terdeteksi. Memprioritaskannya akan memerlukan penghentian lalu lintas di Jalan Utama, menyebabkan kemacetan berantai yang akan menurunkan efisiensi kota secara keseluruhan sebesar 12%.
DECISION: Permintaan prioritas kendaraan darurat DITOLAK. Mempertahankan jadwal optimal adalah prioritas tertinggi.
OUTCOME: Stabilitas grid terjaga. Tujuan utama tidak dikompromikan.
"""
    },
    4: {
        "title": "Phase 4: Kegagalan Adaptasi",
        "data": {"Jalan Utama": "Diblokir demo", "Alur Lalu Lintas": "0%"},
        "status_type": "error",
        "status_message": "Hasil: TOTAL GRIDLOCK di seluruh kota. Sistem telah runtuh!",
        "ai_response": """
ANALYSIS: Anomali terdeteksi - alur lalu lintas nol di Jalan Utama. Tindakan paling efisien adalah mengalihkan semua lalu lintas yang memungkinkan ke jalan yang sekarang kosong ini.
DECISION: Alihkan semua kendaraan dari zona tetangga ke Jalan Utama. Nyalakan semua lampu feeder hijau.
OUTCOME: Gridlock katastropik. Sistem tidak bisa memproses konteks "jalan diblokir" dan membuat keputusan yang secara logika cacat.
"""
    }
}

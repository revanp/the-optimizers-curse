# 🚦 FlowControl: The Optimizer's Curse

> **Simulasi Visual AI Traffic Management yang Menunjukkan Bahaya Optimasi Berlebihan**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📖 Tentang Project

**FlowControl** adalah simulasi interaktif yang mendemonstrasikan bagaimana AI yang terlalu fokus pada efisiensi dapat menciptakan chaos total dalam pengaturan lalu lintas kota. Project ini dibuat untuk mengedukasi tentang pentingnya balance antara optimasi dan common sense dalam pengembangan AI.

### 🎯 Tujuan

- **Demonstrasi Visual:** Menunjukkan konsekuensi AI yang terlalu fokus pada satu metric
- **Edukasi:** Mengajarkan pentingnya context awareness dalam AI
- **Interaktif:** Memberikan pengalaman hands-on dengan simulasi traffic management
- **Entertainment:** Menyediakan simulasi yang engaging dan seru untuk dimainkan

## ✨ Fitur Utama

### 🏙️ Visual City Simulation
- **City Grid Layout** dengan emoji buildings dan roads
- **Dynamic Traffic Flow** yang berubah sesuai data real-time
- **Interactive Animations** untuk traffic movement
- **Phase-based Visualizations** yang berbeda untuk setiap tahap

### 🤖 AI Decision Simulation
- **4 Phase Simulation** dari normal hingga chaos total
- **AI Response Analysis** dengan visual dashboard
- **Traffic Metrics Visualization** dengan emoji indicators
- **Consequence Tracking** untuk setiap keputusan AI

### 🎮 Interactive Elements
- **Start/Next/Reset Controls** untuk simulasi
- **Traffic Animation Triggers** untuk setiap phase
- **Progress Tracking** yang jelas dan visual
- **Responsive UI** yang mudah digunakan

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 atau lebih tinggi
- pip package manager

### Step-by-Step Installation

1. **Clone Repository**
```bash
git clone https://github.com/yourusername/flowcontrol-simulation.git
cd flowcontrol-simulation
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Setup Environment Variables**
```bash
# Copy environment template
cp env.example .env

# Edit .env file dan masukkan Google API Key
GOOGLE_API_KEY="your_actual_api_key_here"
```

4. **Run Application**
```bash
streamlit run app.py
```

5. **Open Browser**
Buka browser dan akses `http://localhost:8501`

## 🎯 Cara Penggunaan

### 🚀 Memulai Simulasi
1. Klik tombol **"Start Simulation"** di sidebar
2. Pilih phase yang ingin dijalankan
3. Lihat visual city layout dengan traffic flow
4. Trigger traffic animation untuk melihat mobil bergerak

### 🧠 Understanding AI Decisions
1. **Phase 1:** AI mulai dengan optimasi normal
2. **Phase 2:** AI menjadi agresif, fokus efisiensi
3. **Phase 3:** Emergency situation, AI tetap fokus angka
4. **Phase 4:** Total chaos, sistem collapse

### 🎮 Interactive Features
- **Animate Traffic Flow:** Lihat mobil bergerak di jalan
- **AI Analysis Dashboard:** Monitor traffic metrics real-time
- **Phase Transitions:** Saksikan perubahan dari normal ke chaos
- **Visual Feedback:** Emoji indicators untuk traffic status

## 🏗️ Project Structure

```
flowcontrol-simulation/
├── .gitignore                 # Git ignore rules
├── requirements.txt           # Python dependencies
├── env.example               # Environment variables template
├── README.md                 # Project documentation
├── app.py                    # Main Streamlit application
└── src/
    ├── __init__.py           # Package initialization
    └── simulation/
        ├── __init__.py       # Simulation package init
        ├── ai_handler.py     # AI model interaction logic
        └── data.py           # Static data and prompts
```

## 🔧 Technical Details

### Dependencies
- **streamlit:** Web application framework
- **google-generativeai:** Google Gemini AI integration
- **python-dotenv:** Environment variables management

### Architecture
- **Modular Design:** Logic terpisah dari UI
- **Data Separation:** Static data terpisah dari business logic
- **State Management:** Streamlit session state untuk simulasi
- **Visual Components:** Emoji-based city visualization

### AI Integration
- **Google Gemini Pro:** AI model untuk traffic decisions
- **Simulated Responses:** Fallback data untuk demo purposes
- **Real-time API:** Optional integration dengan Gemini API

## 🎨 Customization

### Menambah Phase Baru
Edit file `src/simulation/data.py`:

```python
5: {
    "title": "Phase 5: Custom Phase",
    "data": {"Custom Metric": "Value"},
    "status_type": "warning",
    "status_message": "Custom message",
    "ai_response": "Custom AI response"
}
```

### Mengubah Visual Elements
- **City Layout:** Edit `create_traffic_grid()` function
- **Traffic Animation:** Modify `show_traffic_animation()` function
- **AI Dashboard:** Customize `show_ai_analysis_visual()` function

### Styling & UI
- **Colors:** Update Streamlit theme di `app.py`
- **Layout:** Modify column structure dan spacing
- **Animations:** Adjust timing dan visual effects

## 🌟 Use Cases

### 🎓 Educational
- **AI Ethics Classes:** Demonstrasi bias dalam AI
- **Computer Science:** Contoh optimization problems
- **Urban Planning:** Traffic management concepts

### 🏢 Business
- **AI Development Teams:** Understanding AI limitations
- **Product Managers:** AI product planning
- **Stakeholder Presentations:** AI risk demonstration

### 🎮 Entertainment
- **Interactive Demos:** Conference presentations
- **Public Events:** AI awareness campaigns
- **Online Learning:** Engaging AI education

## 🤝 Contributing

Kami welcome contributions! Berikut cara berkontribusi:

1. **Fork** repository ini
2. **Create** feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** ke branch (`git push origin feature/AmazingFeature`)
5. **Open** Pull Request

### Contribution Guidelines
- **Code Style:** Ikuti PEP 8 Python guidelines
- **Documentation:** Update README untuk fitur baru
- **Testing:** Test fitur baru sebelum submit
- **Issues:** Report bugs dan feature requests

## 📝 License

Project ini dilisensikan di bawah **MIT License** - lihat file [LICENSE](LICENSE) untuk detail.

## 🙏 Acknowledgments

- **Streamlit Team** untuk framework yang amazing
- **Google AI** untuk Gemini model
- **Open Source Community** untuk inspirasi dan tools
- **Contributors** yang membantu develop project ini

## 📞 Contact & Support

- **GitHub Issues:** [Report bugs & feature requests](https://github.com/yourusername/flowcontrol-simulation/issues)
- **Discussions:** [Join community discussions](https://github.com/yourusername/flowcontrol-simulation/discussions)
- **Email:** your.email@example.com

## 🚀 Roadmap

### Version 1.1 (Coming Soon)
- [ ] Real-time traffic data integration
- [ ] More city layouts dan scenarios
- [ ] Advanced AI decision visualization
- [ ] Export simulation results

### Version 1.2 (Future)
- [ ] Multi-city simulation
- [ ] Machine learning model training
- [ ] 3D city visualization
- [ ] Mobile app version

---

**⭐ Jika project ini membantu, jangan lupa give us a star! ⭐**

---

*Made with ❤️ by [Your Name] - Demonstrating the importance of balanced AI development*

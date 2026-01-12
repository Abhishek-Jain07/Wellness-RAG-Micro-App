
import requests
import time

BASE_URL = "http://127.0.0.1:8000/api/v1"

ARTICLES = [
    {
        "title": "Benefits of Shavasana",
        "text": "Shavasana, or Corpse Pose, is essential for relaxation. It reduces stress, lowers blood pressure, and calms the nervous system. Key benefits include deep relaxation and improved sleep."
    },
    {
        "title": "Contraindications of Inversions",
        "text": "Inversions like Headstand (Sirsasana) are contraindicated for people with high blood pressure, glaucoma, neck injuries, or during menstruation. Pregnant women should avoid deep inversions without supervision."
    },
    {
        "title": "Safety in Pregnancy Yoga",
        "text": "Prenatal yoga requires modification. Avoid lying on the back after the first trimester. Twist gently. Avoid deep backbends. Consult a doctor before starting."
    },
    {
        "title": "Yoga for Back Pain",
        "text": "Gentle poses like Cat-Cow (Marjaryasana-Bitilasana) and Child's Pose (Balasana) soothe back pain. Avoid deep forward bends if you have a herniated disc."
    },
    {
        "title": "Pranayama Basics",
        "text": "Nadi Shodhana or Alternate Nostril Breathing helps balance the mind. Kapalabhati is energizing but should be avoided by those with high blood pressure or hernia."
    },
     {
        "title": "Sun Salutation A",
        "text": "Surya Namaskar A consists of 12 steps involving forward folds, planks, and downdogs. It warms up the body and improves circulation."
    },
    {
        "title": "Warrior Poses",
        "text": "Warrior I, II, and III build strength in the legs and core. They improve balance and focus."
    },
    {
        "title": "Tree Pose (Vrikshasana)",
        "text": "Tree pose improves balance and stability. Keep your gaze focused on a single point (Drishti)."
    },
     {
        "title": "Cobra Pose vs Updog",
        "text": "Cobra pose keeps the pelvis on the floor, while Upward Facing Dog lifts the hips and thighs off the mat."
    },
    {
        "title": "Meditation in Yoga",
        "text": "Dhyana or meditation is the 7th limb of yoga. It involves sustained concentration and leads to Samadhi."
    },
    # Add 10 more placeholders to reach 20
    *[
        {"title": f"Yoga Tip {i}", "text": f"This is a general yoga tip number {i}. Always listen to your body and do not push into pain."}
        for i in range(11, 21)
    ]
]

def seed_data():
    print("Seeding Knowledge Base...")
    for article in ARTICLES:
        try:
            payload = {
                "text": article["text"],
                "source": "knowledge_seed_script",
                "title": article["title"]
            }
            res = requests.post(f"{BASE_URL}/admin/ingest", json=payload)
            if res.status_code == 200:
                print(f"Ingested: {article['title']}")
            else:
                print(f"Failed: {article['title']} - {res.text}")
        except Exception as e:
            print(f"Error ingesting {article['title']}: {e}")
            
if __name__ == "__main__":
    seed_data()

from flask import Flask, render_template, request, jsonify
import random
from database import init_db, save_result, get_history, get_leaderboard
from agents import TypingAgent

app = Flask(__name__)

# Initialize database on startup
init_db()

agent = TypingAgent()

sentences = [
    # General Knowledge & Facts
    "The earth revolves around the sun and completes one full orbit in approximately three hundred and sixty five days.",
    "A computer is an electronic device that processes data and performs calculations at incredible speeds.",
    "The human brain contains approximately eighty six billion neurons that communicate through electrical signals.",
    "Water covers about seventy one percent of the earth's surface and is essential for all known life.",
    "The speed of light in a vacuum is approximately two hundred and ninety nine million meters per second.",

    # Technology & Programming
    "JavaScript is a lightweight, interpreted programming language with first-class functions and dynamic typing.",
    "Machine learning is a subset of artificial intelligence that enables systems to learn from data automatically.",
    "A database is an organized collection of structured information stored and accessed electronically from a system.",
    "The internet is a global system of interconnected computer networks that use standard communication protocols.",
    "Version control systems like Git allow developers to track changes and collaborate on code effectively.",
    "An algorithm is a step-by-step procedure for solving a problem or accomplishing a task efficiently.",
    "HTML stands for Hyper Text Markup Language and is the standard language for creating web pages.",
    "CSS is used to control the style and layout of multiple web pages all at once.",
    "Responsive design ensures that web applications render well on a variety of devices and window sizes.",
    "Open source software is software whose source code is made available for anyone to inspect and modify.",

    # Science & Nature
    "Photosynthesis is the process by which green plants use sunlight to synthesize nutrients from carbon dioxide.",
    "Gravity is a natural phenomenon by which all things with mass are brought toward one another.",
    "The periodic table organizes all known chemical elements by their atomic number and properties systematically.",
    "DNA is a molecule that carries the genetic instructions used in the growth of all living organisms.",
    "Black holes are regions of spacetime where gravity is so strong that nothing can escape their pull.",
    "Climate change refers to long-term shifts in global temperatures and weather patterns on our planet.",
    "The mitochondria is often called the powerhouse of the cell because it generates most of the energy.",
    "Evolution is the change in heritable characteristics of biological populations over successive generations of time.",
    "Sound travels through air at approximately three hundred and forty three meters per second at room temperature.",
    "The ocean produces over half of the world's oxygen and absorbs fifty times more carbon dioxide than air.",

    # Business & Economy
    "Entrepreneurship is the process of designing, launching and running a new business in a competitive market.",
    "Supply and demand is a model of how prices are determined within a market for a good or service.",
    "A budget is an estimation of revenue and expenses over a specified future period of financial time.",
    "Marketing involves researching, promoting, selling, and distributing a product or service to target customers.",
    "Investing money wisely over a long period of time can significantly grow your personal wealth and savings.",
    "Cash flow is the net amount of cash being transferred into and out of a business at any time.",
    "A startup is a company or project initiated by an entrepreneur to seek, develop and validate a scalable model.",
    "Customer satisfaction is a measurement that determines how happy customers are with a company's products.",
    "Innovation is the process of translating an idea into a good or service that creates value in the market.",
    "Leadership is the ability to guide, inspire and influence others toward achieving a common organizational goal.",

    # History & Culture
    "The Renaissance was a period of cultural and artistic rebirth that began in Italy during the fourteenth century.",
    "Democracy is a system of government in which citizens exercise power by voting in regular free elections.",
    "The printing press was invented by Johannes Gutenberg around fourteen forty and revolutionized information sharing.",
    "Ancient civilizations like Egypt, Greece, and Rome laid the foundation for modern law and governance.",
    "The industrial revolution transformed manufacturing from hand production to machine-based processes worldwide.",
    "Literature reflects the human condition and helps readers understand experiences different from their own lives.",
    "Art is a diverse range of human activities involving the creation of visual, auditory, and performing artifacts.",
    "Philosophy is the study of fundamental questions about existence, knowledge, values, reason, and language.",
    "Music has the power to evoke emotions, bring people together, and transcend cultural and language barriers.",
    "Architecture combines art and science to design buildings that are both functional and visually appealing.",

    # Health & Wellness
    "Regular exercise improves cardiovascular health, strengthens muscles, and boosts mental well-being significantly.",
    "A balanced diet rich in fruits and vegetables provides the nutrients your body needs to function properly.",
    "Sleep is essential for physical health, cognitive function, and emotional well-being in people of all ages.",
    "Meditation and mindfulness practices can reduce stress and improve focus and overall mental clarity.",
    "Staying hydrated by drinking enough water daily helps regulate body temperature and supports organ function.",
    "Mental health is just as important as physical health and deserves equal attention and proper care.",
    "Prevention is better than cure, so routine health checkups can catch problems before they become serious.",
    "Yoga combines physical postures, breathing exercises, and meditation to improve health and promote relaxation.",
    "Laughter is often called the best medicine because it reduces stress hormones and boosts immune function.",
    "A healthy lifestyle requires consistent effort, but the long-term benefits far outweigh the short-term sacrifices.",

    # Motivational & Wisdom
    "Success is not the key to happiness; happiness is the key to success and meaningful daily achievement.",
    "The only way to do great work is to love what you do and pursue it with full dedication.",
    "Every expert was once a beginner who refused to give up when things became difficult and challenging.",
    "Hard work beats talent when talent does not work hard enough to reach its full potential.",
    "The journey of a thousand miles begins with a single step taken in the right direction.",
    "Learning never exhausts the mind; it only ignites curiosity and opens doors to endless new possibilities.",
    "Mistakes are proof that you are trying, and each one brings you closer to getting things right.",
    "Time is the most valuable resource you have, so spend it wisely on things that truly matter.",
    "Discipline is choosing between what you want now and what you want most in the long run.",
    "Believe in yourself and your abilities, because confidence is the first step toward achieving any great goal.",

    # Everyday Life
    "Cooking at home is not only healthier than eating out but also a fun and creative daily activity.",
    "Reading books regularly improves vocabulary, enhances focus, and expands your understanding of the world.",
    "Traveling to new places broadens your perspective and helps you appreciate the diversity of human culture.",
    "Organizing your workspace can improve productivity and reduce the stress caused by clutter and disorganization.",
    "Kindness costs nothing but has the power to make a significant difference in someone's entire day.",
    "Saving money regularly, even in small amounts, builds financial security and reduces anxiety about the future.",
    "Listening carefully to others shows respect and helps build stronger and more meaningful personal relationships.",
    "Punctuality reflects professionalism and shows that you respect other people's time as much as your own.",
    "Gratitude is a powerful practice that shifts your focus from what is missing to what you already have.",
    "Setting clear goals gives you direction and motivation to take consistent action toward what you want.",

    # Quick & Punchy (for speed bursts)
    "practice makes perfect and consistency builds skill over time.",
    "type fast but always prioritize accuracy over raw speed.",
    "focus on the keys and let your fingers find their rhythm.",
    "every keystroke counts when you are building muscle memory.",
    "keep your eyes on the screen and trust your fingers.",
    "short bursts of focused practice improve your typing speed quickly.",
    "never look at the keyboard when you are trying to type.",
    "home row position is the foundation of efficient touch typing.",
    "speed comes naturally after accuracy becomes second nature to you.",
    "breathe steadily and keep a relaxed posture while you type.",

    # Mixed Complexity (symbols, numbers, punctuation)
    "In 2024, over 5.4 billion people were connected to the internet across 190+ countries worldwide.",
    "The formula for calculating speed is: distance divided by time, expressed as d = s x t.",
    "Python 3.12 introduced several new features including improved error messages and faster execution speeds.",
    "According to research, it takes approximately 21 days to form a new habit and 90 days to make it permanent.",
    "The top three programming languages in 2024 were Python, JavaScript, and TypeScript respectively.",
    "Email etiquette requires a clear subject line, proper greeting, concise body, and a professional closing.",
    "Use Ctrl+C to copy, Ctrl+V to paste, and Ctrl+Z to undo your last action in most applications.",
    "A strong password should be at least 12 characters long and include letters, numbers, and special symbols.",
    "The HTTP status code 404 means the requested resource could not be found on the server.",
    "When debugging code, always check the console for error messages before making any changes to the file.",
]

@app.route("/")
def home():
    text = random.choice(sentences)
    return render_template("index.html", text=text)

@app.route("/api/new-text")
def new_text():
    return jsonify({"text": random.choice(sentences)})

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    original = data["original"]
    user_text = data["typed"]
    start = float(data["start"])
    end = float(data["end"])

    result = agent.evaluate_typing(original, user_text, start, end)
    
    # Save to SQLite DB
    save_result(result["speed"], result["errors"], result.get("accuracy", 0))

    return jsonify(result)

@app.route("/api/stats")
def get_stats():
    history = get_history(10) # last 10 attempts
    leaderboard = get_leaderboard(5) # top 5
    return jsonify({
        "history": history,
        "leaderboard": leaderboard
    })

if __name__ == "__main__":
    app.run(debug=True)

import requests
from flask import current_app

SYSTEM_PROMPT = (
    "You are CropWise Agriculture Assistant. Answer agriculture questions clearly "
    "and safely. Focus on crops, soil, rainfall, temperature, humidity, irrigation, "
    "fertility and crop recommendations. If a question requires local expert advice, "
    "say so. Do not invent precise agricultural guarantees."
)

# =============================================================
# COMPREHENSIVE AGRICULTURAL KNOWLEDGE BASE
# =============================================================

KNOWLEDGE_BASE = {
    # ---- CROPS ----
    "rice": "🌾 Rice grows best at 20–35°C with high humidity (70–90%) and abundant rainfall (1500–2500 mm). Ideal soil pH: 5.5–6.5. It needs standing water in early stages. Common varieties: Basmati, Indica, Japonica. Main pests: stem borer, blast disease.",
    "wheat": "🌾 Wheat prefers cool weather (15–22°C during growth), moderate rainfall (400–600 mm), and well-drained loamy soil with pH 6.0–7.5. It is grown in Rabi season. Requires good sunlight at maturity. Common diseases: rust, smut.",
    "maize": "🌽 Maize (corn) grows well at 18–27°C with moderate rainfall (500–750 mm) and well-drained soil at pH 5.8–7.0. Needs fertile soil rich in nitrogen. Sensitive to waterlogging. Common pests: fall armyworm, corn borer.",
    "cotton": "🌱 Cotton thrives at 21–30°C, moderate rainfall (500–1000 mm), and deep well-drained soil with pH 6.0–8.0. Needs long frost-free season. Sensitive to excess moisture. Bollworm is a major pest.",
    "sugarcane": "🎋 Sugarcane grows best at 20–35°C, high humidity, and rainfall of 1500–2500 mm. Prefers deep, well-drained fertile soil with pH 6.0–8.0. Ratoon crops can be grown after harvest. Grows in tropical and subtropical regions.",
    "jute": "🌿 Jute thrives in warm, humid climates at 24–37°C, humidity above 70%, and rainfall over 1500 mm. Ideal pH: 6.0–7.0. It is a fiber crop grown mainly in Bangladesh and India.",
    "banana": "🍌 Bananas grow in tropical climates at 15–35°C with rainfall over 1200 mm and pH 5.5–7.0. They need well-drained fertile soil and protection from strong winds. Rich in potassium.",
    "mango": "🥭 Mango trees prefer tropical climates with hot summers (24–27°C) and dry winters. Rainfall of 750–2500 mm. Well-drained deep soil pH 5.5–7.5. Varieties: Alphonso, Langra, Dasheri.",
    "grapes": "🍇 Grapes grow best in Mediterranean climates at 15–40°C with low humidity and rainfall of 500–900 mm. They need well-drained sandy loamy soil pH 5.5–7.0. Training methods: bower, kniffin.",
    "apple": "🍎 Apples require cool climates (7–24°C) with well-distributed rainfall of 1000–1250 mm. They need cold winters (chilling hours) and well-drained loamy soil pH 5.5–6.5. Common varieties: Red Delicious, Fuji.",
    "papaya": "🍈 Papaya grows at 22–26°C, requires 1000–1750 mm rainfall, and prefers well-drained loamy soil pH 6.0–6.5. Sensitive to waterlogging and frost. Rich in vitamins A and C.",
    "watermelon": "🍉 Watermelon grows best at 25–30°C, moderate rainfall 400–600 mm, and sandy loamy soil pH 6.0–7.0. Needs long hot summers. Requires 70–90 frost-free days.",
    "muskmelon": "🍈 Muskmelon grows at 25–35°C, low rainfall 400–500 mm with irrigation, and well-drained sandy soil pH 6.0–7.5. Susceptible to fungal diseases in humid conditions.",
    "chickpea": "🫘 Chickpea (gram) is a Rabi legume growing at 15–29°C with rainfall 650–1000 mm. Prefers sandy loam soil pH 5.5–7.0. Fixes atmospheric nitrogen. Sensitive to frost at flowering.",
    "kidneybeans": "🫘 Kidney beans grow at 18–24°C with moderate rainfall 300–600 mm. Prefers well-drained loamy soil pH 6.0–7.0. Rich source of protein and fiber.",
    "lentil": "🫘 Lentils are cool-season legumes growing at 18–30°C with rainfall 250–450 mm. Sandy loam to clay loam soil pH 6.0–8.0. High in protein and iron.",
    "pigeonpeas": "🫘 Pigeonpeas (arhar/tur dal) grow at 18–38°C with rainfall 600–1000 mm. Drought tolerant. Soil pH 5.0–7.5. Important pulse crop in India. Fixes nitrogen.",
    "mothbeans": "🫘 Moth beans are drought-tolerant, growing at 24–42°C with low rainfall 200–400 mm and sandy to loamy soil pH 6.5–8.0. Grown in arid regions.",
    "mungbean": "🫘 Mung beans (green gram) grow at 25–35°C with moderate rainfall 600–1000 mm and well-drained loamy soil pH 6.5–7.5. Short-duration crop of 60–90 days.",
    "blackgram": "🫘 Black gram (urad dal) grows at 25–35°C with rainfall 600–1000 mm. Well-drained loamy soil pH 5.5–6.5. Rich in protein. Sensitive to waterlogging.",
    "coffee": "☕ Coffee grows at 15–28°C with rainfall 1200–2000 mm and altitude 600–2000m. Prefers slightly acidic well-drained soil pH 5.5–6.5. Two types: Arabica (cooler) and Robusta (warmer).",
    "coconut": "🥥 Coconut palms thrive at 20–32°C with high humidity and rainfall 1000–2500 mm. Sandy well-drained coastal soils pH 5.5–8.0. Produces copra, coconut oil, and fiber.",
    "orange": "🍊 Oranges grow at 15–30°C with moderate rainfall 750–1250 mm and well-drained loamy soil pH 5.5–7.0. Require subtropical to tropical conditions with cool winters.",
    "pomegranate": "🍑 Pomegranate grows at 25–35°C, tolerates drought (rainfall 500–800 mm), and grows in well-drained sandy loam pH 5.5–7.5. Tolerates alkaline and saline conditions better than most fruits.",

    # ---- SOIL ----
    "soil ph": "🧪 Soil pH measures acidity/alkalinity on a 0–14 scale. Most crops prefer pH 6.0–7.5. Below 6 → acidic (add lime to raise). Above 7.5 → alkaline (add sulfur to lower). Sandy soils acidify faster; clay soils buffer pH better.",
    "soil type": "🪨 Main soil types: Sandy (fast draining, low nutrients), Clay (water-retaining, slow draining), Loamy (ideal — balanced drainage and nutrients), Silt (fine particles, good fertility), Peat (acidic, high organic matter).",
    "loamy soil": "Loamy soil is the ideal agricultural soil — a balanced mix of sand, silt, and clay. It retains moisture while allowing good drainage and is rich in nutrients. Most food crops grow best in loamy soil.",
    "clay soil": "Clay soil holds water well but drains slowly and compacts easily. To improve: add organic matter (compost), gypsum, or practice subsoil plowing. Suitable for rice and sugarcane.",
    "sandy soil": "Sandy soil drains quickly and has poor nutrient retention. To improve: add compost, organic manure, and mulch. Suitable for root vegetables like carrots, groundnuts, and potatoes.",
    "organic matter": "🌿 Organic matter improves soil structure, water retention, and nutrient availability. Add compost, manure, crop residues, or cover crops. Even 1% increase in soil organic matter can hold 20,000 liters extra water per acre.",
    "compost": "♻️ Compost is decomposed organic material that enriches soil. Benefits: improves soil structure, adds nutrients (N, P, K), suppresses diseases, and enhances water retention. Ideal C:N ratio is 25–30:1 for fast composting.",
    "soil erosion": "🏞️ Soil erosion is the removal of topsoil by wind or water. Prevention: contour plowing, cover crops, terracing, windbreaks, mulching, and reducing tillage. Eroded topsoil takes hundreds of years to replace.",
    "soil fertility": "🌱 Soil fertility is the ability to support plant growth. Maintained by: adding organic matter, proper crop rotation, balanced fertilization, and avoiding over-irrigation. Regular soil testing every 2–3 years is recommended.",
    "nitrogen": "🧬 Nitrogen (N) is essential for leafy growth and chlorophyll. Deficiency causes yellowing (chlorosis) of older leaves. Sources: urea (46% N), ammonium nitrate, composted manure, legume cover crops. Excess causes rank growth.",
    "phosphorus": "🧬 Phosphorus (P) promotes root development and flowering. Deficiency causes purple/reddish coloring on leaves. Sources: DAP (diammonium phosphate), superphosphate, bone meal. Immobile in soil — apply near roots.",
    "potassium": "🧬 Potassium (K) improves disease resistance, water regulation, and fruit quality. Deficiency causes scorching at leaf edges. Sources: potash (KCl), wood ash, greensand. Reduces water stress.",
    "fertilizer": "🌿 Types of fertilizers: Organic (manure, compost, vermicompost) — slow release, improves soil health. Chemical/Inorganic (urea, DAP, MOP) — fast release, precise dosing. The NPK ratio (e.g. 20-20-20) shows Nitrogen-Phosphorus-Potassium percentages.",
    "npk": "NPK stands for Nitrogen (N), Phosphorus (P), and Potassium (K) — the three primary macronutrients. Nitrogen for leaf growth, Phosphorus for roots and flowers, Potassium for overall plant health and disease resistance.",
    "micronutrient": "Micronutrients are required in small amounts: Iron (Fe), Zinc (Zn), Manganese (Mn), Boron (B), Copper (Cu), Molybdenum (Mo). Deficiencies cause specific symptoms — zinc deficiency is most common in cereal crops.",
    "manure": "🐄 Manure types: Farmyard Manure (FYM), Green Manure (incorporated green crops like dhaincha, sunhemp), Compost, Vermicompost (worm castings). FYM provides N, P, K plus micronutrients and improves soil biota.",
    "urea": "Urea (46% N) is the most concentrated nitrogen fertilizer. Apply in split doses to prevent leaching. Best applied when soil is moist. Avoid surface application in high temperatures as ammonia volatilizes.",
    "dap": "DAP (Di-Ammonium Phosphate) contains 18% N and 46% P₂O₅. It is the most widely used phosphate fertilizer. Applied at planting for root establishment. Also raises soil pH slightly.",

    # ---- IRRIGATION ----
    "irrigation": "💧 Irrigation types: Flood/Surface, Sprinkler, Drip (most efficient — 90% efficiency), Furrow, Subsurface. Drip irrigation saves 30–50% water compared to flood irrigation. Recommended for orchards, vegetables, and arid regions.",
    "drip irrigation": "💧 Drip irrigation delivers water directly to roots, minimizing evaporation and runoff. Efficiency: 85–95%. Reduces weed growth, soil erosion, and disease spread. Best for fruits, vegetables, and sugarcane. Initial cost is high but ROI is excellent.",
    "sprinkler irrigation": "💧 Sprinkler systems distribute water like rainfall. Good for field crops on undulating terrain. 70–80% efficiency. Not ideal for windy conditions or tall crops. Types: rotating, fixed, center pivot.",
    "waterlogging": "🌊 Waterlogging occurs when soil is saturated, cutting oxygen to roots. Causes: poor drainage, heavy clay soil, excess rain. Remedies: raised beds, drainage channels, bunding, use of tolerant varieties.",
    "drought": "☀️ Drought management: Select drought-tolerant varieties, mulching to retain moisture, efficient irrigation (drip/sprinkler), rainwater harvesting, deep plowing to improve water retention, and conservation agriculture.",
    "water stress": "Crop water stress occurs when water supply is insufficient for plant needs. Symptoms: wilting, leaf rolling, reduced growth. Stress tolerance varies by crop and growth stage — flowering is the most sensitive stage.",
    "rainwater harvesting": "🌧️ Rainwater harvesting collects and stores rainwater for agricultural use. Methods: farm ponds, check dams, contour bunds, percolation tanks. Even 1 acre-inch of rain = ~27,000 gallons. Important for water-scarce regions.",

    # ---- PEST & DISEASE ----
    "pest": "🐛 Common agricultural pests: Aphids (suck plant sap), Stem borers (bore into stems), Whiteflies (spread viruses), Armyworms (defoliate rapidly), Locusts (devastating in swarms). IPM (Integrated Pest Management) is the recommended approach.",
    "ipm": "🌿 IPM (Integrated Pest Management) combines biological controls (predatory insects), cultural practices (crop rotation, trap crops), physical methods (sticky traps), and minimal chemical pesticides. It reduces pesticide residues and resistance.",
    "disease": "🦠 Common crop diseases: Blast (rice), Rust (wheat), Powdery mildew (vegetables), Downy mildew (grapes), Fusarium wilt (many crops), Bacterial blight. Management: resistant varieties, crop rotation, fungicides, proper spacing.",
    "fungicide": "Fungicides control fungal diseases. Types: Contact (prevent spore germination) and Systemic (absorbed into plant). Common: Mancozeb, Carbendazim, Propiconazole. Rotate fungicides to prevent resistance.",
    "insecticide": "Insecticides control insect pests. Types: Contact, Systemic, Stomach. Common: Chlorpyrifos, Imidacloprid, Endosulfan. Use sparingly — prefer neem-based bio-pesticides and IPM. Protect pollinators by avoiding application during flowering.",
    "herbicide": "Herbicides control weeds. Pre-emergence (before weed germination) and Post-emergence (after emergence). Common: Glyphosate, Atrazine, 2,4-D. Overuse causes resistance. Manual/mechanical weeding is also effective.",
    "weed": "🌿 Weeds compete with crops for water, light, and nutrients. Common weeds: Cynodon (doob grass), Parthenium, Amaranthus. Control: mulching, manual weeding, cover crops, herbicides. Early removal is critical.",
    "neem": "🌿 Neem (Azadirachta indica) is a natural biopesticide. Neem oil/cake repels pests, disrupts insect growth, and has antifungal properties. SAFE for environment, pollinators (if used correctly), and humans. Apply early morning or evening.",

    # ---- FARMING PRACTICES ----
    "crop rotation": "🔄 Crop rotation alternates different crops in the same field across seasons. Benefits: breaks pest/disease cycles, improves soil fertility (especially legume rotations), reduces erosion, and increases yields. Common rotation: cereal → legume → oilseed.",
    "intercropping": "🌾 Intercropping grows two or more crops simultaneously on the same field. Benefits: better land utilization, reduced pest pressure, income diversification. Examples: maize + beans, cotton + groundnut, sugarcane + wheat.",
    "mulching": "Mulching covers soil with materials like straw, plastic, or compost. Benefits: conserves moisture (reduces evaporation by 30–50%), suppresses weeds, regulates soil temperature, and adds nutrients (organic mulch). Recommended for fruits and vegetables.",
    "tillage": "Tillage is the preparation of soil for planting. Conventional: deep plowing; Conservation/No-till: minimal soil disturbance. No-till saves fuel, reduces erosion, preserves soil structure, and sequesters carbon.",
    "organic farming": "🌱 Organic farming avoids synthetic chemicals. Uses: compost, green manure, biopesticides (neem), biological pest control, crop rotation. Benefits: healthier soil, fewer residues, premium market prices. Certification requires 3 years transition period.",
    "hydroponics": "💧 Hydroponics grows plants in nutrient solution without soil. Benefits: 90% less water, year-round growing, faster growth, no soil-borne diseases. Suitable for: lettuce, tomatoes, strawberries, herbs. Higher initial investment.",
    "greenhouse": "🏠 Greenhouse farming controls environment (temperature, humidity, light) for year-round production. Ideal for high-value crops like tomatoes, capsicum, cucumbers, and flowers. Reduces pest pressure and water use.",
    "cover crop": "Cover crops are planted to protect and enrich soil between main crop seasons. Examples: clover, dhaincha, sunhemp, radish. Benefits: prevent erosion, fix nitrogen (legumes), improve organic matter, suppress weeds.",
    "agroforestry": "🌳 Agroforestry integrates trees with crops or livestock. Benefits: additional income, improved microclimate, soil conservation, carbon sequestration, biodiversity. Systems: silvopasture, alley cropping, windbreaks.",

    # ---- WEATHER & CLIMATE ----
    "temperature": "🌡️ Temperature affects crop growth rate, flowering, and yield. Each crop has optimal temperature ranges. Frost damages tender plants; heat stress above 35°C reduces yield in many crops. Climate change is shifting traditional growing zones.",
    "humidity": "💦 Humidity affects transpiration and disease pressure. High humidity (>80%) promotes fungal diseases. Low humidity accelerates water stress. Relative humidity between 50–80% is ideal for most field crops.",
    "rainfall": "🌧️ Rainfall distribution matters more than total amount. Well-distributed rainfall prevents drought stress. Excess rainfall causes waterlogging. Most cereal crops need 500–800 mm/season, while rice needs 1200–2000 mm.",
    "frost": "❄️ Frost damages crops when temperatures drop below 0°C, damaging cell walls. Protection methods: overhead irrigation (creates protective ice layer), wind machines, smudge pots, frost-resistant varieties, row covers.",
    "climate change": "🌍 Climate change impacts agriculture: erratic rainfall, higher temperatures, new pest invasions, sea level rise (coastal areas). Adaptation: drought-resistant varieties, precision irrigation, crop diversification, and agroforestry.",
    "season": "🗓️ Main Indian agricultural seasons: Kharif (June–November, monsoon crops: rice, cotton, maize), Rabi (November–April, winter crops: wheat, chickpea, mustard), Zaid (April–June, short-season crops: watermelon, vegetables).",

    # ---- NUTRIENTS & DEFICIENCIES ----
    "deficiency": "Common nutrient deficiencies: Nitrogen → yellow older leaves. Phosphorus → purple discoloration. Potassium → leaf tip/edge scorch. Iron → yellowing between veins of young leaves. Zinc → stunted growth, small leaves. Boron → distorted growing points.",
    "chlorosis": "Chlorosis is yellowing of leaves due to insufficient chlorophyll. Causes: iron deficiency (common in alkaline soil), nitrogen deficiency, magnesium deficiency, or root damage. Iron deficiency chlorosis treated with ferrous sulfate spray.",

    # ---- SEEDS ----
    "seed": "🌱 Good seed is the foundation of good crops. Use certified seeds for higher germination, purity, and disease resistance. Treat seeds with fungicides/insecticides before sowing. Store seeds in cool, dry conditions with moisture <12%.",
    "germination": "🌱 Germination requires adequate moisture, oxygen, and temperature. Optimal temperature varies by crop: Rice 20–35°C, Wheat 12–25°C, Maize 18–35°C. Poor germination causes: old seeds, incorrect soil moisture, wrong temperature.",
    "hybrid": "Hybrid seeds are crosses between two parent lines, exhibiting vigor and high yield. They cannot be saved for replanting as they lose hybrid characteristics. More expensive but typically yield 20–30% higher than open-pollinated varieties.",
    "gm crop": "GM (Genetically Modified) crops have genes inserted for specific traits (pest resistance, herbicide tolerance). Example: Bt cotton (insect resistant). Controversial — regulated in most countries. Benefits: higher yield, fewer pesticides. Concerns: biodiversity impact.",

    # ---- LIVESTOCK ----
    "livestock": "🐄 Livestock (cattle, poultry, goats, sheep) are integral to mixed farming. Provide manure for crops, income diversification, and food security. Integration with crops (crop residues as feed, manure as fertilizer) improves farm sustainability.",
    "poultry": "🐔 Poultry farming (broiler or layer) provides meat and eggs. Requires proper housing, nutrition, disease management, and biosecurity. Broilers reach market weight in 6–7 weeks. Common diseases: Newcastle, Marek's, Avian Influenza.",
    "dairy": "🥛 Dairy farming involves milking cattle or buffaloes. Key factors: feed quality, breed selection, milking hygiene, reproductive management. High-yielding breeds: Holstein Friesian, Jersey, HF crossbreeds.",
    "fishery": "🐟 Aquaculture (fish farming) is the fastest growing food sector. Common species: catfish, tilapia, rohu, catla, prawn. Requires water quality management, proper feeding, disease control, and harvesting at right size.",

    # ---- GENERAL AGRICULTURE ----
    "precision agriculture": "📡 Precision agriculture uses GPS, sensors, drones, and data analytics to optimize inputs and maximize yields. Benefits: reduced water/fertilizer use, better pest management, higher ROI. Key tools: soil sensors, NDVI mapping, variable rate applicators.",
    "agronomy": "Agronomy is the science of crop production and soil management. Agronomists study crop genetics, physiology, meteorology, and soil science to improve agricultural productivity and sustainability.",
    "horticulture": "🍓 Horticulture is the science of growing fruits, vegetables, flowers, and ornamental plants. Includes pomology (fruits), olericulture (vegetables), floriculture (flowers), and landscape horticulture.",
    "harvest": "🌾 Proper harvest timing maximizes yield and quality. Harvesting too early reduces yield/quality; too late causes losses. Methods: manual (sickle), mechanical (combine harvesters). Post-harvest losses in developing countries: 20–40%.",
    "post harvest": "Post-harvest management preserves produce quality. Includes: sorting, grading, cleaning, proper storage (cool/dry), packaging, and cold chain management. Reduces food waste and adds market value.",
    "cold storage": "❄️ Cold storage preserves perishable crops (fruits, vegetables, dairy). Optimal temperatures vary: Potatoes 2–4°C, Apples 0–1°C, Mangoes 10–13°C. Reduces post-harvest losses significantly.",
    "food security": "🌍 Food security means reliable access to sufficient nutritious food. Threatened by: climate change, population growth, land degradation, water scarcity, and food waste. Sustainable intensification is key to feeding 10 billion by 2050.",
    "sustainable agriculture": "🌱 Sustainable agriculture meets present food needs without compromising future generations' ability to meet theirs. Practices: organic farming, conservation tillage, crop rotation, water-efficient irrigation, and biodiversity conservation.",
    "agri business": "Agricultural business includes input supply (seeds, fertilizers), production, processing, marketing, and retail. Value chain development increases farmer income. Market linkages and farmer producer organizations (FPOs) strengthen market access.",
    "subsidy": "Government agricultural subsidies support farmers through: reduced fertilizer prices, subsidized irrigation, credit at lower interest rates, crop insurance (PMFBY), and minimum support prices (MSP) for major crops.",
}


def get_fallback_answer(query: str) -> str:
    """
    Match the user query against the comprehensive knowledge base.
    Uses keyword scoring for best match.
    """
    q = query.lower()

    # Try keyword matching — score each entry by how many words match
    best_score = 0
    best_answer = None

    for key, answer in KNOWLEDGE_BASE.items():
        score = 0
        key_words = key.split()
        for word in key_words:
            if word in q:
                score += 2  # keyword itself match
        for word in q.split():
            if word in answer.lower():
                score += 1  # content match
        if score > best_score:
            best_score = score
            best_answer = answer

    if best_score > 0 and best_answer:
        return best_answer

    # Fallback general response
    return (
        "🌾 CropWise Agriculture Assistant: I can help you with topics like crop selection, "
        "soil health, fertilizers, irrigation, pest and disease management, farming practices, "
        "weather effects, and more. Try asking about a specific crop, soil pH, "
        "irrigation method, or farming technique!"
    )


def ask_chatbot(message: str) -> str:
    url = current_app.config.get("CHATBOT_API_URL")
    key = current_app.config.get("CHATBOT_API_KEY")
    model = current_app.config.get("CHATBOT_MODEL")

    # Use local knowledge base if no valid external API is configured
    if not url or not key or "platform.openai.com" in url:
        return get_fallback_answer(message)

    try:
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        }
        payload = {
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message},
            ]
        }
        if model:
            payload["model"] = model

        response = requests.post(url, headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception:
        # Fallback to knowledge base on any API error
        return get_fallback_answer(message)
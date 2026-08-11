import { useEffect, useState } from "react";
import { Droplets, History, Leaf, Thermometer, CloudRain, FlaskConical } from "lucide-react";
import { getPredictionHistory, recommendCrop } from "../services/recommendationService";
import Loading from "../components/Loading";
import ErrorMessage from "../components/ErrorMessage";

const initialForm = { temperature: "", humidity: "", ph: "", rainfall: "" };

const fields = [
  { key: "temperature", label: "Temperature", unit: "°C", icon: Thermometer, min: -20, max: 60 },
  { key: "rainfall", label: "Rainfall", unit: "mm", icon: CloudRain, min: 0, max: 5000 },
  { key: "humidity", label: "Humidity", unit: "%", icon: Droplets, min: 0, max: 100 },
  { key: "ph", label: "Soil pH", unit: "", icon: FlaskConical, min: 0, max: 14 }
];

export default function Recommendation() {
  const [form, setForm] = useState(initialForm);
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const [historyLoading, setHistoryLoading] = useState(true);

  const loadHistory = () => {
    setHistoryLoading(true);
    getPredictionHistory()
      .then((res) => setHistory(res.predictions || []))
      .catch(() => setHistory([]))
      .finally(() => setHistoryLoading(false));
  };

  useEffect(loadHistory, []);

  const submit = async (e) => {
    e.preventDefault();
    setError("");
    setResult(null);
    const values = Object.fromEntries(Object.entries(form).map(([k, v]) => [k, Number(v)]));
    if (Object.values(form).some((v) => v === "")) return setError("Please enter all four values.");
    if (values.humidity < 0 || values.humidity > 100) return setError("Humidity must be between 0 and 100%.");
    if (values.ph < 0 || values.ph > 14) return setError("Soil pH must be between 0 and 14.");
    if (values.rainfall < 0) return setError("Rainfall cannot be negative.");
    setBusy(true);
    try {
      const res = await recommendCrop(values);
      setResult(res.prediction);
      loadHistory();
    } catch (err) {
      setError(err.response?.data?.error || "Could not generate a recommendation.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <p className="eyebrow">AI-POWERED AGRICULTURE</p>
          <h1>Crop Recommendation</h1>
          <p className="muted">Enter four environmental conditions to predict the most suitable crop.</p>
        </div>
        <div className="header-icon"><Leaf size={26} /></div>
      </div>

      <div className="recommend-grid">
        <section className="card">
          <h2>Environmental conditions</h2>
          <p className="muted small">The trained SVM/XGBoost model uses only these four features.</p>
          <ErrorMessage message={error} />
          <form className="input-grid" onSubmit={submit}>
            {fields.map(({ key, label, unit, icon: Icon, min, max }) => (
              <label className="input-card" key={key}>
                <span className="input-label"><Icon size={18} />{label}</span>
                <div className="number-input">
                  <input type="number" step="any" min={min} max={max} value={form[key]} onChange={(e) => setForm({ ...form, [key]: e.target.value })} placeholder="Enter value" />
                  <span>{unit}</span>
                </div>
              </label>
            ))}
            <button className="primary-button full" disabled={busy}>{busy ? "Predicting..." : "Recommend Crop"}</button>
          </form>
        </section>

        <section className="card result-card">
          {busy ? <Loading text="Running ML prediction..." /> : result ? (
            <>
              <p className="eyebrow">RECOMMENDATION</p>
              <div className="crop-badge"><Leaf size={22} /></div>
              <h2 className="crop-name">{result.crop}</h2>
              <p className="confidence">Confidence <strong>{Number(result.confidence).toFixed(2)}%</strong></p>
              <div className="result-details">
                <div><span>Model</span><strong>{result.model_name || "Best classifier"}</strong></div>
                <div><span>Inputs</span><strong>4 environmental features</strong></div>
              </div>
            </>
          ) : (
            <>
              <div className="empty-icon"><SproutIcon /></div>
              <h2>Your result appears here</h2>
              <p className="muted">Enter temperature, rainfall, humidity and soil pH, then run the model.</p>
            </>
          )}
        </section>
      </div>

      <section className="card history-card" id="history">
        <div className="section-title"><div><h2><History size={20} /> Recommendation History</h2><p className="muted small">Your previous predictions saved in PostgreSQL.</p></div></div>
        {historyLoading ? <Loading /> : history.length === 0 ? <p className="muted">No predictions yet.</p> : (
          <div className="table-wrap">
            <table>
              <thead><tr><th>Date</th><th>Temperature</th><th>Humidity</th><th>pH</th><th>Rainfall</th><th>Crop</th><th>Confidence</th></tr></thead>
              <tbody>{history.map((p) => (
                <tr key={p.id}>
                  <td>{new Date(p.created_at).toLocaleString()}</td>
                  <td>{p.temperature}</td><td>{p.humidity}%</td><td>{p.ph}</td><td>{p.rainfall} mm</td>
                  <td><strong>{p.recommended_crop}</strong></td><td>{Number(p.confidence).toFixed(2)}%</td>
                </tr>
              ))}</tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}

function SproutIcon() {
  return <Leaf size={38} />;
}
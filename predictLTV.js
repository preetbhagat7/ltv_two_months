const { PythonShell } = require("python-shell");

// ---------------- PREDICT FUNCTION ----------------
function predictLTV(inputFeatures) {
  return new Promise((resolve, reject) => {
    const options = {
      mode: "text",
      pythonOptions: ["-u"],
      scriptPath: ".",          // predict.py location
      args: [JSON.stringify(inputFeatures)]
    };

    let result = null;

    const pyshell = new PythonShell("predict.py", options);

    pyshell.on("message", message => {
      // Python prints ONLY JSON → safe to parse last message
      result = message;
    });

    pyshell.end(err => {
      if (err) return reject(err);
      try {
        resolve(JSON.parse(result));
      } catch (e) {
        reject("Invalid JSON from Python: " + result);
      }
    });
  });
}

// ---------------- TEST INPUT ----------------
const inputFeatures = {
  device_tier: 4,
  device_recency: 4,
  avg_intent: 0.80,
  avg_person_score: 0.90,
  sum_purchases: 1,
  sum_order_items: 2,
  sum_is_engaged: 3,
  avg_session_duration_sec: 500
};

// ---------------- RUN ----------------
predictLTV(inputFeatures)
  .then(result => console.log("✅ LTV Prediction:", result))
  .catch(err => console.error("❌ Error:", err));

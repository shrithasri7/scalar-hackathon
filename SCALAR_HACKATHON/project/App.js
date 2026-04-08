import React, { useState } from "react";

const buttonStyle = {
  padding: "10px 14px",
  marginRight: "8px",
  marginBottom: "8px",
  border: "1px solid #ccc",
  borderRadius: "6px",
  background: "#f5f5f5",
  cursor: "pointer",
};

function App() {
  const [state, setState] = useState(null);
  const [reward, setReward] = useState(null);
  const [done, setDone] = useState(false);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const startTask = async () => {
    setLoading(true);
    try {
      const response = await fetch("http://localhost:5000/start");
      const data = await response.json();
      setState(data);
      setReward(null);
      setDone(false);
      setHistory([]);
    } catch (error) {
      console.error("Failed to start task:", error);
    } finally {
      setLoading(false);
    }
  };

  const sendAction = async (action) => {
    setLoading(true);
    try {
      const response = await fetch("http://localhost:5000/step", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ action }),
      });
      const data = await response.json();
      setState(data.state);
      setReward(data.reward);
      setDone(data.done);
      setHistory((previous) => [
        ...previous,
        {
          action,
          reward: data.reward,
          done: data.done,
        },
      ]);
    } catch (error) {
      console.error("Failed to send action:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        maxWidth: "800px",
        margin: "40px auto",
        padding: "24px",
        fontFamily: "Arial, sans-serif",
      }}
    >
      <h1>AI Work Assistant Environment</h1>

      <button style={buttonStyle} onClick={startTask} disabled={loading}>
        {loading ? "Loading..." : "Start Task"}
      </button>

      {state && (
        <div
          style={{
            marginTop: "20px",
            padding: "16px",
            border: "1px solid #ddd",
            borderRadius: "8px",
          }}
        >
          <h3>Current State</h3>
          <p><strong>Task Type:</strong> {state.task_type}</p>
          <p><strong>Input:</strong> {JSON.stringify(state.input)}</p>
          <p><strong>Progress:</strong> {state.progress}</p>

          <div style={{ marginTop: "16px" }}>
            <button
              style={buttonStyle}
              onClick={() => sendAction("classify_email")}
              disabled={loading || done}
            >
              classify_email
            </button>
            <button
              style={buttonStyle}
              onClick={() => sendAction("assign_priority")}
              disabled={loading || done}
            >
              assign_priority
            </button>
            <button
              style={buttonStyle}
              onClick={() => sendAction("extract_info")}
              disabled={loading || done}
            >
              extract_info
            </button>
            <button
              style={buttonStyle}
              onClick={() => sendAction("generate_response")}
              disabled={loading || done}
            >
              generate_response
            </button>
          </div>

          <div style={{ marginTop: "16px" }}>
            <p><strong>Reward:</strong> {reward !== null ? reward : "-"}</p>
            <p><strong>Done:</strong> {done ? "true" : "false"}</p>
          </div>
        </div>
      )}

      <div style={{ marginTop: "24px" }}>
        <h3>Step History</h3>
        {history.length === 0 ? (
          <p>No steps yet.</p>
        ) : (
          <ul>
            {history.map((item, index) => (
              <li key={index}>
                Step {index + 1}: action={item.action}, reward={item.reward}, done={String(item.done)}
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}

export default App;

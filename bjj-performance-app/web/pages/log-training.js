import { useState } from "react";
import axios from "axios";

export default function LogTraining() {
  const [rounds, setRounds] = useState(5);
  const [minutes, setMinutes] = useState(5);
  const [rpe, setRpe] = useState(7);

  const submit = async () => {
    await axios.post("http://localhost:8000/training", null, {
      params: { rounds, minutes, rpe }
    });
    alert("Saved!");
  };

  return (
    <div>
      <h2>Log Training</h2>
      <input onChange={e => setRounds(e.target.value)} placeholder="Rounds" />
      <input onChange={e => setMinutes(e.target.value)} placeholder="Minutes" />
      <input onChange={e => setRpe(e.target.value)} placeholder="RPE" />
      <button onClick={submit}>Save</button>
    </div>
  );
}
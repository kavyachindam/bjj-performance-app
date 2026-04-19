import { useEffect, useState } from "react";
import axios from "axios";

export default function Dashboard() {
  const [load, setLoad] = useState(0);

  useEffect(() => {
    axios.get("https://bjj-api.onrender.com/load")
      .then(res => setLoad(res.data.training_load));
  }, []);

  return (
    <div>
      <h2>Training Load</h2>
      <p>{load}</p>
    </div>
  );
}
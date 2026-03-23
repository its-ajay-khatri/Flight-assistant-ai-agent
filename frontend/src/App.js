// frontend/App.js

import { useState } from "react";
import axios from "axios";

function App() {
  const [form, setForm] = useState({
    origin: "",
    destination: "",
    date: "",
    preference: "cheapest"
  });

  const [result, setResult] = useState(null);

  const search = async () => {
    const res = await axios.post("http://localhost:8000/search", form);
    setResult(res.data);
  };

  return (
    <div>
      <h2>Flight AI Agent ✈️</h2>

      <input placeholder="Origin" onChange={e => setForm({...form, origin: e.target.value})} />
      <input placeholder="Destination" onChange={e => setForm({...form, destination: e.target.value})} />
      <input type="date" onChange={e => setForm({...form, date: e.target.value})} />

      <select onChange={e => setForm({...form, preference: e.target.value})}>
        <option value="cheapest">Cheapest</option>
        <option value="fastest">Fastest</option>
        <option value="balanced">Balanced</option>
      </select>

      <button onClick={search}>Search</button>

      {result && (
        <div>
          <h3>Best Flight</h3>
          <p>Price: ₹{result?.structured?.price}</p>
          <p>Duration: {result?.structured?.duration} mins</p>
          <p>{result?.message}</p>
        </div>
      )}
    </div>
  );
}

export default App;
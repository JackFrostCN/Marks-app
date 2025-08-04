import React, { useState } from "react";
import PersonForm from "./components/PersonForm";
import PersonList from "./components/PersonList";

function App() {
  const [refresh, setRefresh] = useState(false);
  const handleRefresh = () => setRefresh(!refresh);

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h1>Marks Management System</h1>
      <PersonForm onAdded={handleRefresh} />
      <PersonList key={refresh} />
    </div>
  );
}

export default App;

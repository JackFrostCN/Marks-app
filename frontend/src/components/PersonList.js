import React, { useEffect, useState } from "react";

function PersonList() {
  const [people, setPeople] = useState([]);

  const fetchPeople = async () => {
    const res = await fetch("http://localhost:5000/list");
    const data = await res.json();
    setPeople(data);
  };

  const deletePerson = async (id) => {
    await fetch(`http://localhost:5000/delete/${id}`, {
      method: "DELETE",
    });
    fetchPeople();
  };

  useEffect(() => {
    fetchPeople();
  }, []);

  return (
    <div>
      <h2>People List</h2>
      <ul>
        {people.map((p) => (
          <li key={p.id}>
            {p.name} - {p.subject} - {p.marks}
            <button onClick={() => deletePerson(p.id)} style={{ marginLeft: "10px" }}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default PersonList;

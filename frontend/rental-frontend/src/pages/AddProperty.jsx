import { useState } from "react";
import { useNavigate } from "react-router-dom";
import API from "../services/api";

function AddProperty() {
  const [title, setTitle] = useState("");
  const [location, setLocation] = useState("");
  const [rent, setRent] = useState("");
  const [error, setError] = useState("");
  const navigate = useNavigate();

 const handleSubmit = async (e) => {
  e.preventDefault();
  const owner_id = parseInt(localStorage.getItem("userId"));
  console.log({ title, location, rent, owner_id }); // <-- debug

  try {
    await API.post(
      "/properties/",
      { title, location, rent_per_day: parseFloat(rent), owner_id },
      { headers: { "X-User-Id": owner_id, "X-Role": "owner" } }
    );
    alert("Property added successfully");
    navigate("/");
  } catch (err) {
    console.error(err.response?.data); // <-- see backend error
    setError(err.response?.data?.detail || "Failed to add property");
  }
};


  return (
    <div className="col-md-6 mx-auto mt-5">
      <h3>Add Property</h3>
      {error && <div className="alert alert-danger">{error}</div>}
      <form onSubmit={handleSubmit}>
        <div className="mb-3">
          <label>Title</label>
          <input type="text" className="form-control" value={title} onChange={(e) => setTitle(e.target.value)} required />
        </div>
        <div className="mb-3">
          <label>Location</label>
          <input type="text" className="form-control" value={location} onChange={(e) => setLocation(e.target.value)} required />
        </div>
        <div className="mb-3">
          <label>Rent per day</label>
          <input type="number" className="form-control" value={rent} onChange={(e) => setRent(e.target.value)} required />
        </div>
        <button className="btn btn-primary w-100">Add Property</button>
      </form>
    </div>
  );
}

export default AddProperty;

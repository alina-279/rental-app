import { useState, useEffect } from "react";
import { useNavigate, useParams } from "react-router-dom";
import API from "../services/api";

function EditProperty() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [title, setTitle] = useState("");
  const [location, setLocation] = useState("");
  const [rent, setRent] = useState("");
  const [error, setError] = useState("");

  const role = localStorage.getItem("role");
  const userId = parseInt(localStorage.getItem("userId"));

  useEffect(() => {
    const fetchProperty = async () => {
      try {
        const res = await API.get("/properties/");
        const prop = res.data.find((p) => p.id === parseInt(id));
        if (!prop) throw new Error("Property not found");
        setTitle(prop.title);
        setLocation(prop.location);
        setRent(prop.rent_per_day);
      } catch (err) {
        alert(err.message);
        navigate("/");
      }
    };
    fetchProperty();
  }, [id]);

  const handleUpdate = async (e) => {
    e.preventDefault();
    try {
      await API.put(
        `/properties/${id}`,
        { title, location, rent_per_day: parseFloat(rent), owner_id: userId },
        { headers: { "X-User-Id": userId, "X-Role": role } }
      );
      alert("Property updated successfully");
      navigate("/");
    } catch (err) {
      setError(err.response?.data?.detail || "Update failed");
    }
  };

  return (
    <div className="col-md-6 mx-auto mt-5">
      <h3>Edit Property</h3>
      {error && <div className="alert alert-danger">{error}</div>}
      <form onSubmit={handleUpdate}>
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
        <button className="btn btn-primary w-100">Update Property</button>
      </form>
    </div>
  );
}

export default EditProperty;

import { useEffect, useState } from "react";
import API from "../services/api";

function PropertyList() {
  const [properties, setProperties] = useState([]);
  const [error, setError] = useState("");

  const role = localStorage.getItem("role");
  const userId = parseInt(localStorage.getItem("userId"));

  useEffect(() => {
    const fetchProperties = async () => {
      try {
        const res = await API.get("/properties/");
        setProperties(res.data);
      } catch (err) {
        setError("Failed to load properties");
      }
    };
    fetchProperties();
  }, []);

  const handleDelete = async (id) => {
    if (!window.confirm("Are you sure you want to delete this property?")) return;

    try {
      await API.delete(`/properties/${id}`, {
        headers: { "X-User-Id": userId, "X-Role": role },
      });
      setProperties(properties.filter((p) => p.id !== id));
      alert("Property deleted successfully");
    } catch (err) {
      alert(err.response?.data?.detail || "Failed to delete property");
    }
  };

  // ----------- FIXED HANDLEBOOK -----------
  const handleBook = async (prop) => {
    if (!prop || !prop.id) {
      alert("Invalid property selected");
      return;
    }

    const start_date = prompt("Enter start date (YYYY-MM-DD):");
    const end_date = prompt("Enter end date (YYYY-MM-DD):");
    if (!start_date || !end_date) return;

    try {
      await API.post(
        "/bookings/",
        { property_id: prop.id, start_date, end_date, user_id: userId },
        { headers: { "X-User-Id": userId, "X-Role": role } }
      );
      alert("Booking successful!");
    } catch (err) {
      alert(err.response?.data?.detail || "Booking failed");
    }
  };

  return (
    <div>
      <h3>Properties</h3>
      {error && <div className="alert alert-danger">{error}</div>}

      {properties.map((property) => (
        <div key={property.id} className="card mb-3">
          <div className="card-body">
            <h5 className="card-title">{property.title}</h5>
            <p className="card-text">
              Location: {property.location} <br />
              Rent: ${property.rent_per_day}/day
            </p>

            {role === "owner" && property.owner_id === userId && (
              <>
                <a href={`/edit-property/${property.id}`} className="btn btn-warning me-2">Edit</a>
                <button className="btn btn-danger" onClick={() => handleDelete(property.id)}>Delete</button>
              </>
            )}

            {role === "renter" && (
              <button className="btn btn-primary" onClick={() => handleBook(property)}>Book</button>
            )}
          </div>
        </div>
      ))}
    </div>
  );
}

export default PropertyList;


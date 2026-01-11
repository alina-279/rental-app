import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import API from "../services/api";

function Dashboard() {
  const [properties, setProperties] = useState([]);
  const [bookings, setBookings] = useState([]);
  const [error, setError] = useState("");

  const navigate = useNavigate();
  const role = localStorage.getItem("role");
  const userId = parseInt(localStorage.getItem("userId"));
  const userName = localStorage.getItem("name") || "User";

  useEffect(() => {
    // Redirect to login if not logged in
    if (!role || !userId) {
      navigate("/login");
      return;
    }

    // -------- OWNER DASHBOARD --------
    const fetchOwnerData = async () => {
      try {
        // Fetch all properties
        const resProps = await API.get("/properties/", {
          headers: { "X-User-Id": userId, "X-Role": role },
        });

        const myProperties = resProps.data.filter((p) => p.owner_id === userId);
        setProperties(myProperties);

        // Fetch bookings for owner's properties
        let allBookings = [];
        for (let prop of myProperties) {
          const resBookings = await API.get(`/bookings/property/${prop.id}`, {
            headers: { "X-User-Id": userId, "X-Role": role },
          });
          allBookings = [...allBookings, ...resBookings.data];
        }
        setBookings(allBookings);
      } catch (err) {
        setError("Failed to load owner data");
      }
    };

    // -------- RENTER DASHBOARD --------
    const fetchRenterData = async () => {
      try {
        const res = await API.get(`/bookings/user/${userId}`, {
          headers: { "X-User-Id": userId, "X-Role": role },
        });
        setBookings(res.data);
      } catch (err) {
        setError("Failed to load your bookings");
      }
    };

    if (role === "owner") fetchOwnerData();
    if (role === "renter") fetchRenterData();
  }, [role, userId, navigate]);

  // -------- OWNER ACTIONS --------
  const handleDeleteProperty = async (id) => {
    if (!window.confirm("Delete this property?")) return;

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

  // -------- RENTER ACTIONS --------
  const handleCancelBooking = async (bookingId) => {
    if (!window.confirm("Cancel this booking?")) return;

    try {
      await API.patch(
        `/bookings/${bookingId}/cancel`,
        {},
        { headers: { "X-User-Id": userId, "X-Role": role } }
      );
      setBookings(
        bookings.map((b) =>
          b.booking_id === bookingId ? { ...b, status: "cancelled" } : b
        )
      );
      alert("Booking cancelled");
    } catch (err) {
      alert(err.response?.data?.detail || "Failed to cancel booking");
    }
  };

  return (
    <div className="container mt-4">
      <h3>Welcome, {userName}!</h3>
      {error && <div className="alert alert-danger">{error}</div>}

      {/* -------- OWNER DASHBOARD -------- */}
      {role === "owner" && (
        <div>
          <h4>Your Properties</h4>
          {properties.length === 0 && <p>You have no properties yet.</p>}
          {properties.map((p) => (
            <div key={p.id} className="card mb-3">
              <div className="card-body">
                <h5 className="card-title">{p.title}</h5>
                <p className="card-text">
                  Location: {p.location} <br />
                  Rent: ${p.rent_per_day}/day
                </p>
                <a href={`/edit-property/${p.id}`} className="btn btn-warning me-2">
                  Edit
                </a>
                <button
                  className="btn btn-danger"
                  onClick={() => handleDeleteProperty(p.id)}
                >
                  Delete
                </button>
              </div>
            </div>
          ))}

          <h4>Bookings on Your Properties</h4>
          {bookings.length === 0 && <p>No bookings yet.</p>}
          {bookings.map((b) => (
            <div key={b.booking_id} className="card mb-3">
              <div className="card-body">
                <p>
                  Property ID: {b.property_id} <br />
                  Renter ID: {b.user_id} <br />
                  Start: {b.start_date} <br />
                  End: {b.end_date} <br />
                  Total: ${b.total_amount} <br />
                  Status: {b.status}
                </p>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* -------- RENTER DASHBOARD -------- */}
      {role === "renter" && (
        <div>
          <h4>My Bookings</h4>
          {bookings.length === 0 && <p>No bookings yet.</p>}
          {bookings.map((b) => (
            <div key={b.booking_id} className="card mb-3">
              <div className="card-body">
                <h5 className="card-title">Property ID: {b.property_id}</h5>
                <p>
                  Start: {b.start_date} <br />
                  End: {b.end_date} <br />
                  Total: ${b.total_amount} <br />
                  Status: {b.status}
                </p>
                {b.status !== "cancelled" && (
                  <button
                    className="btn btn-danger"
                    onClick={() => handleCancelBooking(b.booking_id)}
                  >
                    Cancel Booking
                  </button>
                )}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default Dashboard;

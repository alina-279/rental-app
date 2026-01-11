import { useState } from "react";
import { useNavigate, Link } from "react-router-dom"; // import Link
import API from "../services/api";

function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
  e.preventDefault();

  try {
    const res = await API.post("/users/login", { email, password });

    // Save info from backend
    localStorage.setItem("token", res.data.token);
    localStorage.setItem("role", res.data.role);       // "owner" or "renter"
    localStorage.setItem("userId", res.data.user_id);
    localStorage.setItem("name", res.data.name || "User");

    alert("Login successful!");

    // Redirect based on role
    if (res.data.role === "owner") {
      navigate("/dashboard");  // owner dashboard
    } else if (res.data.role === "renter") {
      navigate("/");           // renter goes to PropertyList
    }
  } catch (err) {
    setError("Invalid email or password");
  }
};


  return (
    <div className="col-md-6 mx-auto mt-5">
      <h3>Login</h3>

      {error && <div className="alert alert-danger">{error}</div>}

      <form onSubmit={handleSubmit}>
        <div className="mb-3">
          <label>Email</label>
          <input
            type="email"
            className="form-control"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
        </div>

        <div className="mb-3">
          <label>Password</label>
          <input
            type="password"
            className="form-control"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
        </div>

        <button className="btn btn-primary w-100">Login</button>
      </form>

      {/* ✅ Register link */}
      <p className="mt-3 text-center">
        Don't have an account? <Link to="/register">Register here</Link>
      </p>
    </div>
  );
}

export default Login;

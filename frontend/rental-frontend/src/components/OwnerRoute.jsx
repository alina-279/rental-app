import { Navigate } from "react-router-dom";

function OwnerRoute({ children }) {
  const token = localStorage.getItem("token");
  const role = localStorage.getItem("role");

  if (!token || role !== "owner") {
    return (
      <div className="alert alert-warning mt-3">
        Access denied. Only property owners can view this page.
      </div>
    );
  }

  return children;
}

export default OwnerRoute;


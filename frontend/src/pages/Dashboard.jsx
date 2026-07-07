import { useEffect, useState } from "react";
import axios from "axios";

function Dashboard() {
  const [dashboard, setDashboard] = useState({
    total_projects: 0,
    total_analyses: 0,
    pdf_reports: 0,
    ai_reports: 0,
    latest_projects: [],
  });

  useEffect(() => {
    fetchDashboard();
  }, []);

  const fetchDashboard = async () => {
    try {
      const token = localStorage.getItem("access");

      const response = await axios.get(
        "http://127.0.0.1:8000/api/dashboard/",
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      );

      setDashboard(response.data);
    } catch (error) {
      console.error(error);
      alert("Dashboard could not be loaded.");
    }
  };

  return (
    <div className="container mt-5">

      <h1 className="text-center mb-5">
        CodeGuardianAI Dashboard
      </h1>

      <div className="row g-4">

        <div className="col-md-3">
          <div className="card shadow text-center p-3">
            <h5>Total Projects</h5>
            <h2>{dashboard.total_projects}</h2>
          </div>
        </div>

        <div className="col-md-3">
          <div className="card shadow text-center p-3">
            <h5>Total Analyses</h5>
            <h2>{dashboard.total_analyses}</h2>
          </div>
        </div>

        <div className="col-md-3">
          <div className="card shadow text-center p-3">
            <h5>PDF Reports</h5>
            <h2>{dashboard.pdf_reports}</h2>
          </div>
        </div>

        <div className="col-md-3">
          <div className="card shadow text-center p-3">
            <h5>AI Reports</h5>
            <h2>{dashboard.ai_reports}</h2>
          </div>
        </div>

      </div>

      <div className="card shadow mt-5">

        <div className="card-header">
          <h4>Recent Projects</h4>
        </div>

        <div className="card-body">

          {dashboard.latest_projects.length === 0 ? (
            <p>No projects found.</p>
          ) : (
            <table className="table">

              <thead>

                <tr>
                  <th>ID</th>
                  <th>Name</th>
                  <th>Status</th>
                  <th>Created</th>
                </tr>

              </thead>

              <tbody>

                {dashboard.latest_projects.map((project) => (

                  <tr key={project.id}>
                    <td>{project.id}</td>
                    <td>{project.name}</td>
                    <td>{project.status}</td>
                    <td>{project.created_at}</td>
                  </tr>

                ))}

              </tbody>

            </table>
          )}

        </div>

      </div>

    </div>
  );
}

export default Dashboard;
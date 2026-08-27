import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  getStats,
  replanSchedule,
} from "../services/api";
import {

  CalendarDays,

  Users,

  Building2,

  DoorOpen,

  AlertTriangle,

  RefreshCw,

  ChevronRight,

} from "lucide-react";

function StatCard({ title, value, change, icon: Icon }) {
  return (
    <div className="stat-card">
      <div className="stat-top">
        <div className="icon-box">
          <Icon size={20} />
        </div>

        <span className="stat-change">
          {change}
        </span>
      </div>

      <div className="stat-value">
        {value}
      </div>

      <div className="stat-title">
        {title}
      </div>
    </div>
  );
}

function Sidebar() {
  return (
    <aside className="sidebar">

      <div className="brand">
        <div className="brand-icon">
          ◈
        </div>

        <div>
          <h2>Placely</h2>
          <span>Placement OS</span>
        </div>
      </div>

      <nav>
        <div className="nav-section">
          MANAGEMENT
        </div>

        <a className="nav-item active">
          <CalendarDays size={18} />
          Dashboard
        </a>

      <Link
  to="/replanning"
  className="nav-item"
>
  <RefreshCw size={18} />
  Replanning
</Link>

        <a className="nav-item">
          <Building2 size={18} />
          Companies
        </a>

        <a className="nav-item">
          <Users size={18} />
          Students
        </a>

        <a className="nav-item">
          <DoorOpen size={18} />
          Rooms
        </a>

        <div className="nav-section">
          INSIGHTS
        </div>

        <a className="nav-item">
          <RefreshCw size={18} />
          Replanning
        </a>
      </nav>

      <div className="sidebar-footer">
        <div className="profile">
          <div className="avatar">
            AP
          </div>

          <div>
            <strong>Coordinator</strong>
            <small>Administrator</small>
          </div>
        </div>
      </div>
    </aside>
  );
}

export default function Dashboard() {

 const handleReplan = async () => {
  try {
    await replanSchedule({
      disruption_type: "company_delay",
      company_name: "Microsoft",
      delay_hours: 2,
      panel_id: null,
      student_name: null,
      room_id: null,
    });

    alert("Schedule replanned successfully!");

    // Reload dashboard data
    window.location.reload();

  } catch (error) {
    console.error(error);
    alert("Replanning failed");
  }
};
  const [stats, setStats] = useState(null);
  const [schedule, setSchedule] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadDashboard() {
      try {
        const [statsData, scheduleData] =
          await Promise.all([
            getStats(),
            fetch("http://localhost:8000/api/schedule/recent")
              .then((response) => {
                if (!response.ok) {
                  throw new Error("Schedule request failed");
                }

                return response.json();
              }),
          ]);

        setStats(statsData);
        setSchedule(scheduleData.schedule);
      } catch (error) {
        console.error(error);
        setError("Unable to connect to backend");
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  const dashboardStats = stats
    ? [
        {
          title: "Interviews",
          value: stats.scheduled,
          change: `${stats.success_rate}% scheduled`,
          icon: CalendarDays,
        },
        {
          title: "Students",
          value: stats.students,
          change: "Registered",
          icon: Users,
        },
        {
          title: "Rooms",
          value: `${stats.rooms}`,
          change: "Available",
          icon: DoorOpen,
        },
        {
          title: "Unscheduled",
          value: stats.unscheduled,
          change: "Needs attention",
          icon: AlertTriangle,
        },
      ]
    : [];

  return (
    <div className="app">

      <Sidebar />

      <main className="main">

        <header className="header">

          <div>
            <p className="eyebrow">
              TUESDAY · AUG 25, 2026
            </p>

            <h1>
              Good morning, Coordinator 👋
            </h1>

            <p className="subtitle">
              Here's what's happening during placement week.
            </p>
          </div>

          <div className="header-actions">
            <button className="notification">
              🔔
            </button>

            <button className="profile-button">
              AP
            </button>
          </div>

        </header>

        {loading && (
          <div className="loading">
            Loading placement data...
          </div>
        )}

        {error && (
          <div className="error">
            {error}
          </div>
        )}

        {!loading && !error && stats && (
          <>
            <section className="stats-grid">

              {dashboardStats.map((stat) => (
                <StatCard
                  key={stat.title}
                  {...stat}
                />
              ))}

            </section>

            <section className="content-grid">

              <div className="panel schedule-panel">

                <div className="panel-header">

                  <div>
                    <h2>Today's Schedule</h2>

                    <p>
                      Live interview allocation
                    </p>
                  </div>

                  <button className="view-button">
                    View all
                    <ChevronRight size={16} />
                  </button>

                </div>

                <div className="table-wrapper">

                  <table>

                    <thead>
                      <tr>
                        <th>TIME</th>
                        <th>COMPANY</th>
                        <th>STUDENT</th>
                        <th>ROOM</th>
                        <th>PANEL</th>
                        <th>STATUS</th>
                      </tr>
                    </thead>

                    <tbody>

                      {schedule
                        .slice(0, 10)
                        .map((item) => (

                        <tr key={item.id}>

                          <td className="time">
                            {item.start}
                          </td>

                          <td>
                            <strong>
                              {item.company_name}
                            </strong>
                          </td>

                          <td>
                            {item.student_name}
                          </td>

                          <td>
                            {item.room_name}
                          </td>

                          <td>
                            {item.panel_id}
                          </td>

                          <td>
                            <span className="status confirmed">
                              Scheduled
                            </span>
                          </td>

                        </tr>

                      ))}

                    </tbody>

                  </table>

                </div>

              </div>

              <div className="panel disruption-panel">

                <div className="panel-header">

                  <div>
                    <h2>Live Alerts</h2>

                    <p>
                      Requires attention
                    </p>
                  </div>

                  <span className="alert-count">
                    {stats.unscheduled}
                  </span>

                </div>

                <div className="alert-card">

                  <div className="alert-icon">
                    <AlertTriangle size={20} />
                  </div>

                  <div className="alert-content">

                    <h3>
                      Unscheduled interviews
                    </h3>

                    <p>
                      Some interviews could not be
                      allocated.
                    </p>

                    <span>
                      {stats.unscheduled} interviews
                      require attention
                    </span>

                  </div>

                </div>

               <button
  className="replan-button"
  onClick={handleReplan}
>
  <RefreshCw size={18} />
  Replan Schedule
</button>
                  

              </div>

            </section>
          </>
        )}

      </main>

    </div>
  );
}
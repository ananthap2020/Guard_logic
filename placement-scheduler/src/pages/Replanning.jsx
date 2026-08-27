import { useState } from "react";
import { RefreshCw, AlertTriangle } from "lucide-react";
import { replanSchedule } from "../services/api";

export default function Replanning() {
  const [disruptionType, setDisruptionType] = useState("company_delay");

  const [companyName, setCompanyName] = useState("Microsoft");
  const [delayHours, setDelayHours] = useState(2);

  const [panelId, setPanelId] = useState("");
  const [studentName, setStudentName] = useState("");
  const [roomId, setRoomId] = useState("");

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const handleReplan = async () => {
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const request = {
        disruption_type: disruptionType,

        company_name:
          disruptionType === "company_delay"
            ? companyName
            : null,

        delay_hours:
          disruptionType === "company_delay"
            ? Number(delayHours)
            : null,

        panel_id:
          disruptionType === "panel_unavailable"
            ? panelId
            : null,

        student_name:
          disruptionType === "student_withdrawal"
            ? studentName
            : null,

        room_id:
          disruptionType === "room_unavailable"
            ? roomId
            : null,
      };

      const response = await replanSchedule(request);

      console.log("Replan result:", response);

      setResult(response.result);
    } catch (err) {
      console.error(err);
      setError("Replanning failed. Please check the backend.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="replanning-page">

      <div className="page-header">
        <div>
          <p className="eyebrow">PLACEMENT MANAGEMENT</p>

          <h1>Replanning</h1>

          <p className="subtitle">
            Handle disruptions and automatically reallocate interviews.
          </p>
        </div>
      </div>

      <div className="replanning-grid">

        {/* DISRUPTION FORM */}

        <div className="panel">

          <div className="panel-header">
            <div>
              <h2>Create Disruption</h2>
              <p>
                Select the event affecting the schedule.
              </p>
            </div>

            <AlertTriangle size={22} />
          </div>

          <div className="form-group">

            <label>
              Disruption Type
            </label>

            <select
              value={disruptionType}
              onChange={(e) => {
                setDisruptionType(e.target.value);
                setResult(null);
                setError("");
              }}
            >
              <option value="company_delay">
                Company Delay
              </option>

              <option value="panel_unavailable">
                Panel Unavailable
              </option>

              <option value="student_withdrawal">
                Student Withdrawal
              </option>

              <option value="room_unavailable">
                Room Unavailable
              </option>
            </select>

          </div>


          {/* COMPANY DELAY */}

          {disruptionType === "company_delay" && (
            <>
              <div className="form-group">

                <label>
                  Company Name
                </label>

                <input
                  type="text"
                  value={companyName}
                  onChange={(e) =>
                    setCompanyName(e.target.value)
                  }
                  placeholder="Example: Microsoft"
                />

              </div>

              <div className="form-group">

                <label>
                  Delay Hours
                </label>

                <input
                  type="number"
                  min="1"
                  value={delayHours}
                  onChange={(e) =>
                    setDelayHours(e.target.value)
                  }
                />

              </div>
            </>
          )}


          {/* PANEL */}

          {disruptionType === "panel_unavailable" && (
            <div className="form-group">

              <label>
                Panel ID
              </label>

              <input
                type="text"
                value={panelId}
                onChange={(e) =>
                  setPanelId(e.target.value)
                }
                placeholder="Example: C001-P01"
              />

            </div>
          )}


          {/* STUDENT */}

          {disruptionType === "student_withdrawal" && (
            <div className="form-group">

              <label>
                Student Name
              </label>

              <input
                type="text"
                value={studentName}
                onChange={(e) =>
                  setStudentName(e.target.value)
                }
                placeholder="Example: Manish Bhat"
              />

            </div>
          )}


          {/* ROOM */}

          {disruptionType === "room_unavailable" && (
            <div className="form-group">

              <label>
                Room ID
              </label>

              <input
                type="text"
                value={roomId}
                onChange={(e) =>
                  setRoomId(e.target.value)
                }
                placeholder="Example: R06"
              />

            </div>
          )}


          <button
            className="replan-button"
            onClick={handleReplan}
            disabled={loading}
          >

            <RefreshCw
              size={18}
              className={loading ? "spin" : ""}
            />

            {loading
              ? "Replanning..."
              : "Replan Schedule"}

          </button>


          {error && (
            <div className="error">
              {error}
            </div>
          )}

        </div>


        {/* RESULT */}

        <div className="panel">

          <div className="panel-header">

            <div>
              <h2>Replan Result</h2>

              <p>
                Changes made to the schedule.
              </p>
            </div>

          </div>


          {!result && !loading && (
            <div className="empty-state">

              <RefreshCw size={32} />

              <p>
                No replanning result yet.
              </p>

              <span>
                Create a disruption to begin.
              </span>

            </div>
          )}


          {loading && (
            <div className="empty-state">

              <RefreshCw
                size={32}
                className="spin"
              />

              <p>
                Calculating new schedule...
              </p>

            </div>
          )}


          {result && (
            <div className="result-content">

              <div className="result-summary">

                <div>
                  <strong>
                    {result.changes?.length || 0}
                  </strong>

                  <span>
                    Changes
                  </span>
                </div>

              </div>


              {result.changes?.map((change, index) => (

                <div
                  className="change-card"
                  key={index}
                >

                  <div>

                    <strong>
                      {change.student || "Interview"}
                    </strong>

                    <span>
                      {change.interview_id}
                    </span>

                  </div>

                  <div className="change-status">

                    {change.status}

                  </div>

                  <p>
                    {change.reason}
                  </p>

                </div>

              ))}

            </div>
          )}

        </div>

      </div>

    </div>
  );
}
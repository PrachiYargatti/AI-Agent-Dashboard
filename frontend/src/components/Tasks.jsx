import { useState } from "react";
import api, { getErrorMessage } from "../services/api";
import useApi from "../hooks/useApi";

function Tasks() {
  const [title, setTitle] = useState("");
  const [adding, setAdding] = useState(false);
  const [actionError, setActionError] = useState("");
  const [reloadKey, setReloadKey] = useState(0);

  const { data, loading, error } = useApi("/tasks", null, reloadKey);
  const tasks = Array.isArray(data) ? data.filter((task) => task.title) : [];

  const reload = () => setReloadKey((key) => key + 1);

  const addTask = async () => {
    const trimmedTitle = title.trim();
    if (!trimmedTitle) return;

    try {
      setAdding(true);
      setActionError("");
      await api.post("/tasks", { title: trimmedTitle, status: "Pending" });
      setTitle("");
      reload();
    } catch (err) {
      setActionError(getErrorMessage(err, "Unable to add the task."));
    } finally {
      setAdding(false);
    }
  };

  const deleteTask = async (id) => {
    try {
      setActionError("");
      await api.delete(`/tasks/${id}`);
      reload();
    } catch (err) {
      setActionError(getErrorMessage(err, "Unable to delete the task."));
    }
  };

  return (
    <div className="card">
      <h2>📋 Tasks</h2>

      <div className="task-input-container">
        <input
          type="text"
          placeholder="Add a new task..."
          value={title}
          maxLength={200}
          onChange={(e) => setTitle(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") addTask();
          }}
        />
        <button className="primary-btn" onClick={addTask} disabled={adding}>
          {adding ? "Adding..." : "Add"}
        </button>
      </div>

      {actionError && <p className="empty-state">{actionError}</p>}

      <div className="tasks-list">
        {error ? (
          <p className="empty-state">{error}</p>
        ) : loading && tasks.length === 0 ? (
          <p className="loading-state">Loading tasks...</p>
        ) : tasks.length === 0 ? (
          <p className="empty-state">No tasks found</p>
        ) : (
          tasks.map((task) => (
            <div key={task._id} className="task-item">
              <span>{task.title}</span>
              <button className="delete-btn" onClick={() => deleteTask(task._id)}>
                Delete
              </button>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default Tasks;

import { useEffect, useState } from "react";
import { User } from "./types/user";
import {
  addUser,
  deleteUser,
  getUsers,
  patchUser,
  updateUser,
  getUsersByRole,
} from "./services/userService";

const CrudDemo = () => {
  const [users, setUsers] = useState<User[]>([]);

  const [user, setUser] = useState({
    name: "",
    email: "",
    role: "",
  });
  const [searchRole, setSearchRole] = useState("");
  const [editingId, setEditingId] = useState<number | null>(null);

  
  const fetchUsers = async () => {
    try {
      const response = await getUsers();
      setUsers(response.data);
      console.log(response);
    } catch (error) {
      alert("Failed to load users. Please try again.");
      console.error(error);
    }
  };

  useEffect(() => {
    fetchUsers();
  }, []);

  const handleSearchByRole = async () => {
  try {
    const response = await getUsersByRole(searchRole);

    setUsers(response.data);
  } catch (error) {
    console.error(error);
  }
};
 
  const handleAddUser = async () => {
    try {
      const response = await addUser(user);

      setUsers([...users, response.data]);

      setUser({
        name: "",
        email: "",
        role: "",
      });
    } catch (error) {
      console.error(error);
    }
  };

  const handleEdit = (selectedUser: User) => {
    setEditingId(selectedUser.id);

    setUser({
      name: selectedUser.name,
      email: selectedUser.email,
      role: selectedUser.role,
    });
  };

  const handleUpdateUser = async () => {
    if (editingId === null) return;

    try {
      const response = await updateUser(editingId, user);

      setUsers(
        users.map((u) =>
          u.id === editingId ? response.data : u
        )
      );

      setEditingId(null);

      setUser({
        name: "",
        email: "",
        role: "",
      });
    } catch (error) {
      console.error(error);
    }
  };

  const handlePatch = async (id: number) => {
    const newRole = prompt("Enter new role");

    if (!newRole) return;

    try {
      const response = await patchUser(id, newRole);

      setUsers(
        users.map((u) =>
          u.id === id ? response.data : u
        )
      );
    } catch (error) {
      console.error(error);
    }
  };

  const handleDelete = async (id: number) => {
    try {
      await deleteUser(id);

      setUsers(users.filter((u) => u.id !== id));
    } catch (error) {
      console.error(error);
    }
  };
    return (
    <div style={{ padding: "20px" }}>
      <h3>Search by Role</h3>

      <input
        type="text"
        placeholder="Enter Role"
        value={searchRole}
        onChange={(e) => setSearchRole(e.target.value)}
      />

      <button
        onClick={handleSearchByRole}
        style={{ marginLeft: "10px" }}>
        Search
      </button>

      <button
        onClick={fetchUsers}
        style={{ marginLeft: "10px" }}>
        Show All
      </button>
      <h1>CRUD Demo</h1>

      <input
        type="text"
        placeholder="Name"
        value={user.name}
        onChange={(e) =>
          setUser({ ...user, name: e.target.value })
        }
      />

      <br />
      <br />

      <input
        type="email"
        placeholder="Email"
        value={user.email}
        onChange={(e) =>
          setUser({ ...user, email: e.target.value })
        }
      />

      <br />
      <br />

      <input
        type="text"
        placeholder="Role"
        value={user.role}
        onChange={(e) =>
          setUser({ ...user, role: e.target.value })
        }
      />

      <br />
      <br />

      {editingId === null ? (
        <button onClick={handleAddUser}>Add User</button>
      ) : (
        <button onClick={handleUpdateUser}>
          Update User
        </button>
      )}

      <hr />

      <h2>Users</h2>

      {users.map((user) => (
        <div
          key={user.id}
          style={{
            border: "1px solid gray",
            padding: "10px",
            marginBottom: "10px",
            borderRadius: "8px",
          }}
        >
          <p>
            <strong>Name:</strong> {user.name}
          </p>

          <p>
            <strong>Email:</strong> {user.email}
          </p>

          <p>
            <strong>Role:</strong> {user.role}
          </p>

          <button onClick={() => handleEdit(user)}>
            Edit (PUT)
          </button>

          <button
            onClick={() => handlePatch(user.id)}
            style={{ marginLeft: "10px" }}
          >
            Patch Role
          </button>

          <button
            onClick={() => handleDelete(user.id)}
            style={{ marginLeft: "10px" }}
          >
            Delete
          </button>
        </div>
      ))}
    </div>
  );
};

export default CrudDemo;
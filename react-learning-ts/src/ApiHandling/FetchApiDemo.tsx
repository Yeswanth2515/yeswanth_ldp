import { useEffect, useState } from "react";

type User ={
  id: number;
  name: string;
  email: string;
  role: string;
}

const FetchDemo = () => {
  const [users, setUsers] = useState<User[]>([]);

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    const response = await fetch("http://localhost:3000/users");

    const data = await response.json();

    setUsers(data);
  };

  return (
    <div>
      <h1>Fetch API Demo</h1>

      {users.map((user) => (
        <div key={user.id}>
          <h3>{user.name}</h3>
          <p>{user.email}</p>
          <p>{user.role}</p>
          <hr />
        </div>
      ))}
    </div>
  );
};

export default FetchDemo;
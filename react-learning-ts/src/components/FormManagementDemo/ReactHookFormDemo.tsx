import { useForm } from "react-hook-form";
function ReactHookFormDemo() {
  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm();
  const onSubmit = (data: unknown) => {
    console.log(data);
  };
  return (
    <>
    <h3>React Hook Form </h3>
    <form onSubmit={handleSubmit(onSubmit)}>
      <input
        placeholder="Enter Name"
        {...register("name", {
          required: "Name is required",
        })}
      />
      <br />
      {errors.name && <p>{errors.name.message as string}</p>}
      <br />
      <input
        type="password"
        placeholder="Enter password"
        {...register("password", {
        required: "Password is required",
        minLength: {
        value: 6,
        message: "Password must be at least 6 characters",
        },
        })}
        />
      <br />
      {errors.password && <p>{errors.password.message as string}</p>}
      <br />
      <button type="submit">
        Submit
      </button>
    </form>
    </>
  );
}

export default ReactHookFormDemo;
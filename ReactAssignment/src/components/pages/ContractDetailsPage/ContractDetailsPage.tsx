import { useParams } from "react-router-dom";

const ContractDetailsPage = () => {
  const { id } = useParams();
  return <h1>Contract ID: {id}</h1>;
};
export default ContractDetailsPage;
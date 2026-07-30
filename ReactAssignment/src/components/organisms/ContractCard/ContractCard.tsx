import { Box, Card, Stack } from "@mui/material";
import { useEffect, useState } from "react";
import { getContracts } from "../../../services/contractService";
import ContractHeader from "../../molecules/ContractHeader/ContractHeader";
import ContractTableHeader from "../../molecules/ContractTableHeader/ContractTableHeader";
import ContractTableRow from "../../molecules/ContractTableRow/ContractTableRow";
import type { Contract } from "../../../types/contract";
import { CircularProgress} from "@mui/material";
const ContractCard = () => {
  const [contracts, setContracts] = useState<Contract[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  useEffect(() => {
  const fetchContracts = async () => {
    try {
      const data = await getContracts();
      setContracts(data);
      
    } catch (error) {
      console.error("Failed to fetch contracts:", error);
    }
    finally {
      setIsLoading(false);
    }
  };

  fetchContracts();
  }, []);
  if (isLoading) {
  return (
    <Box
      sx={{display:"flex",
      justifyContent:"center",
      alignItems:"center",
      minHeight:"300px"}}
    >
      <CircularProgress />
    </Box>
  );
}
  return (
    <Card
      elevation={0}
      sx={{
        width: "100%",
        mb:3,
        borderRadius: "16px",
        p: 2.5,
        display: "flex",
        flexDirection: "column",
        bgcolor: "background.paper",
        color: "text.primary",
      }}
    >
      <Stack
        spacing={0.1}
        sx={{
          height: "100%",
        }}
      >
        <ContractHeader />

        {/* <Box
          sx={{
            flex: 1,
            overflowX: "auto",
            overflowY: "auto",

            "&::-webkit-scrollbar": {
              height: "8px",
              width: "8px",
            },

            "&::-webkit-scrollbar-thumb": {
              backgroundColor: "#C4C4C4",
              borderRadius: "8px",
            },

            "&::-webkit-scrollbar-track": {
              backgroundColor: "transparent",
            },
          }}
        > */}
          <Box
            sx={{
              minWidth: {
                xs: "950px",
                lg: "100%",
              },
            }}
          >
            <ContractTableHeader />

            {contracts.map((contract) => (
              <ContractTableRow
                key={contract.id}
                contractName={contract.contractName}
                type={contract.type}
                perPayment={contract.perPayment}
                termLength={contract.termLength}
                paybackAmount={contract.paybackAmount}
              />
            ))}
          </Box>
        {/* </Box> */}
      </Stack>
    </Card>
  );
};

export default ContractCard;
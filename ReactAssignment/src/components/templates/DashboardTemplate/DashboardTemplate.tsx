import { Box, Grid, Stack } from "@mui/material";

import Sidebar from "../../organisms/Sidebar/Sidebar";
import Header from "../../organisms/Header/Header";
import BackNavigation from "../../molecules/BackNavigation/BackNavigation";
import ContractCard from "../../organisms/ContractCard/ContractCard";
import SummaryCard from "../../organisms/SummaryCard/SummaryCard";

const DashboardTemplate = () => {
  return (
    <Box
      sx={{
        display: "flex",
        height: "100vh",
        bgcolor: "background.default",
        overflow:"hidden",
      }}
    >
      <Sidebar />

      <Box
        sx={{
          flex: 1,
          px: 4,
          py: 2,
          overflow: "hidden",
          display:"flex",
          flexDirection:"column",
        }}
      >
        <Stack spacing={2}
        sx={{height:"100%"}}
        >
          <Header />

          <BackNavigation />

          <Grid container spacing={2.5}
          sx={{flex:1,}}
          >
            <Grid size={{ xs: 12, lg: 9 }}>
              <ContractCard />
            </Grid>

            <Grid size={{ xs: 12, lg: 3 }}>
              <SummaryCard />
            </Grid>
          </Grid>
        </Stack>
      </Box>
    </Box>
  );
};

export default DashboardTemplate;
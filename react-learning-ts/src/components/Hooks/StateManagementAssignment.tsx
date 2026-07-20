import { useState } from "react";
import { Box, Button, Chip, Stack, Typography } from "@mui/material";

type Candidate = {
  name: string;
  adverseAction: string;
  status: string;
  location: string;
  date: string;
};

function StateManagementAssignment() {
  const [candidate, setCandidate] = useState<Candidate>({
    name: "John Smith",
    adverseAction: "-",
    status: "CLEAR",
    location: "Barrouallie",
    date: "2/22/2022",
  });

  const handlePreAdverseAction = () => {
    setCandidate((prev) => ({
      ...prev,
      adverseAction: "ADVERSE ACTION",
      status: "CONSIDER",
    }));
  };

  return (
    <Box sx={{ p: 5 }}>
      <Box
        sx={{
          border: "1px solid #E5E7EB",
          borderRadius: 1,
          bgcolor: "white",
          px: 4,
          py: 2,
        }}
      >
        <Stack
          direction="row"
          sx={{justifyContent:"space-between",alignItems:"center"}}
          
        >
          <Typography
            color="primary"
            sx={{ width: 180 ,fontWeight:1000}}
          >
            {candidate.name}
          </Typography>

          <Box sx={{ width: 180 }}>
            {candidate.adverseAction === "-" ? (
              <Typography color="text.secondary">-</Typography>
            ) : (
              <Chip
                label={candidate.adverseAction}
                size="small"
                color="warning"
              />
            )}
          </Box>

          <Box sx={{ width: 150 }}>
            <Chip
              label={candidate.status}
              size="small"
              color={
                candidate.status === "CLEAR"
                  ? "success"
                  : "warning"
              }
            />
          </Box>

          <Typography sx={{ width: 180 }}>
            {candidate.location}
          </Typography>

          <Typography sx={{ width: 120 }}>
            {candidate.date}
          </Typography>
        </Stack>
      </Box>

      <Button
        variant="contained"
        sx={{ mt: 4 }}
        onClick={handlePreAdverseAction}
      >
        Pre Adverse Action
      </Button>
    </Box>
  );
}

export default StateManagementAssignment;
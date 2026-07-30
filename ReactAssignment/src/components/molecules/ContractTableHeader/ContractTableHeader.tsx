import { Box, Checkbox, Grid } from "@mui/material";

import Typography from "../../atoms/Typography/Typography";

const ContractTableHeader = () => {
  return (
    <Box
      sx={{
        color:"text.secondary",
        width: "100%",
        px: 2,
        py: 2,
        borderBottom: "1px solid #2D2D2D",
        backgroundColor: "action.hover",
      }}
    >
      <Grid
        container
        sx={{
          alignItems: "center",
        }}
      >
        <Grid size={0.5}>
          <Checkbox />
        </Grid>

        <Grid size={2.5}>
          <Typography variant="subtitle2">
            Name
          </Typography>
        </Grid>

        <Grid size={2}>
          <Typography variant="subtitle2">
            Type
          </Typography>
        </Grid>

        <Grid size={2.5}>
          <Typography variant="subtitle2">
            Per Payment
          </Typography>
        </Grid>

        <Grid size={2}>
          <Typography variant="subtitle2">
            Term Length
          </Typography>
        </Grid>

        <Grid size={2.5}>
          <Typography variant="subtitle2">
            Payback Amount
          </Typography>
        </Grid>
      </Grid>
    </Box>
  );
};

export default ContractTableHeader;
// import { Box, Checkbox, Grid } from "@mui/material";

// import Typography from "../../atoms/Typography/Typography";

// const ContractTableHeader = () => {
//   return (
//     <Box
//       sx={{
//         bgcolor: "background.default",
//         borderRadius: "12px 12px 0 0",
//         px: 2,
//         py: 2,
//       }}
//     >
//       <Grid
//         container
//         alignItems="center"
//       >
//         <Grid size={0.7}>
//           <Checkbox />
//         </Grid>

//         <Grid size={2.3}>
//           <Typography
//             variant="body2"
//             color="text.secondary"
//           >
//             Name
//           </Typography>
//         </Grid>

//         <Grid size={1.5}>
//           <Typography
//             variant="body2"
//             color="text.secondary"
//           >
//             Type
//           </Typography>
//         </Grid>

//         <Grid size={2}>
//           <Typography
//             variant="body2"
//             color="text.secondary"
//           >
//             Per Payment
//           </Typography>
//         </Grid>

//         <Grid size={2}>
//           <Typography
//             variant="body2"
//             color="text.secondary"
//           >
//             Term Length
//           </Typography>
//         </Grid>

//         <Grid size={2}>
//           <Typography
//             variant="body2"
//             color="text.secondary"
//           >
//             Payback Amount
//           </Typography>
//         </Grid>
//       </Grid>
//     </Box>
//   );
// };

// export default ContractTableHeader;
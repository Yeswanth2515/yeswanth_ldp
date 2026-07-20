  // <Container maxWidth="sm">
    // <Box
    //   sx={{
    //     height: "100vh",
    //     display: "flex",
    //     justifyContent: "center",
    //     alignItems: "center",
    //     bgcolor: "background.default",
    //   }}
    // >
    //   <Box
    //     sx={{
    //       width: 350,
    //       p: 4,
    //       borderRadius: 3,
    //       bgcolor: "background.paper",
    //       boxShadow: 5,
    //     }}
    //   >
    //     <Stack spacing={3}>
    //       <Typography
    //         variant="h4"
    //         align="center"
    //         color="primary"
    //       >
    //         Welcome
    //       </Typography>

    //       <Typography
    //         variant="body2"
    //         align="center"
    //         color="text.secondary"
    //       >
    //         Login to continue
    //       </Typography>

    //       <TextField
    //         label="Email"
    //         type="email"
    //         fullWidth
    //       />

    //       <TextField
    //         label="Password"
    //         type="password"
    //         fullWidth
    //       />

    //       <Button
    //         variant="contained"
    //         fullWidth
    //         startIcon={<LoginIcon />}
    //       >
    //         Login
    //       </Button>

    //       <Link
    //         href="#"
    //         underline="hover"
    //         align="center"
    //       >
    //         Forgot Password?
    //       </Link>
    //     </Stack>
    //   </Box>
    // </Box>
    // </Container>


    <Container maxWidth="sm">
  <Grid
    container
    justifyContent="center"
    alignItems="center"
    sx={{ minHeight: "100vh" }}
  >
    <Grid item xs={12} sm={8} md={5}>
      <Paper elevation={4} sx={{ p: 4,width: "100%" }}>
    
        <Stack spacing={3}>
            <Typography
            variant="h4"
            align="center"
            color="primary">
            Welcome
          </Typography>
          <Typography variant="h4">
            Login to continue
          </Typography>

          <TextField label="Email" fullWidth />

          <TextField
            label="Password"
            type="password"
            fullWidth
          />

          <Button variant="contained" startIcon={<LoginIcon />}>
            Login
          </Button>
          <Link
            href="#"
            underline="hover"
            align="center"
          >
            Forgot Password?
          </Link>
        </Stack>
      </Paper>
    </Grid>
  </Grid>
</Container>
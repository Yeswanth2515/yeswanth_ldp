import { useState } from "react";

import CandidateLayout from "../../components/templates/CandidateLayout/CandidateLayout";
import { candidateData } from "../../data/candidateData";
import { Candidate } from "../../types/Candidate";
function StateManagementAssignment() {
  const [candidate, setCandidate] = useState<Candidate>(candidateData);

  const handlePreAdverseAction = () => {
    setCandidate((prevCandidate) => ({
      ...prevCandidate,
      adverseAction: "PRE ADVERSE ACTION",
      status: "CONSIDER",
    }));
  };

  return (
    <CandidateLayout
      candidate={candidate}
      onPreAdverseAction={handlePreAdverseAction}
    />
  );
}

export default StateManagementAssignment;
//string
let myName: string = "Yeswanth";
let myClz: string = "SRKR";
let myProjectName: string = "AI Resume Builder";
console.log("I am " + myName + " from " + myClz + " and my project is " + myProjectName + ".");
// //number
let myProjectTeam: number = 10;
let myProjectExecutionTime: number = 5.5;

// //boolean
let isProjectCompleted: boolean = false;
let isProjectInDevelopment: boolean = true;

//undefined
let projectCompletionDate: (undefined | string) = undefined;
projectCompletionDate = "10-07-2026";
console.log("Project Completion Date: " + projectCompletionDate);

//any
let storeAnyThing: any;
storeAnyThing = "I am learning TypeScript";
storeAnyThing = 100;
storeAnyThing = true;
console.log("Store Any Thing: " + storeAnyThing);


//array
let mySkills: string[] = ["HTML", "CSS", "JAVASCRIPT"]
let SkillProficiency: number[] = [8, 7, 6];
let mySkillsAndProficiency: (string | number)[] = ["HTML", "CSS", 7, "JAVASCRIPT", 6, 8];
console.log("My Skills: " + mySkills);
console.log("Skill Proficiency: " + SkillProficiency);
console.log("My Skills and Proficiency: " + mySkillsAndProficiency);

mySkills.push("TYPESCRIPT");
SkillProficiency.push(8);
mySkillsAndProficiency.pop();
console.log("After Modification - My Skills: " + mySkills);
console.log("After Modification - Skill Proficiency: " + SkillProficiency);
console.log("After Modification - My Skills and Proficiency: " + mySkillsAndProficiency);

//tuple
let interviewDetails: [string, string, number][] = [
    ["Google", 'SDE-1', 45],
    ["Microsoft", 'SDE-1', 50],
    ["Amazon", 'SDE-1', 60]
];
console.log("Interview Details: " + interviewDetails);
interviewDetails.map((interview) => {
    console.log(interview);
    let [companyName, Role, interviewDuration] = interview;
    console.log("Company Name: " + companyName);
    console.log("Role: " + Role);
    console.log("Interview Duration: " + interviewDuration + " mins");
})

//Object
let projectDetails: {
    projectName: string,
    projectDescription: string,
    teamSize: number,
    isCompleted: boolean
} = {
    projectName: 'AI Resume Builder',
    projectDescription: 'An AI-powered resume builder that helps users create professional resumes quickly and easily.',
    teamSize: 10,
    isCompleted: true
};

console.log("Project Details: ", projectDetails);


//enums
enum ProjectStatus {
    inProgress = "Project is in Progress",
    complete = "Project is Completed",
    onHold = "Project is On Hold"
}

console.log("What is the Project Status?")
console.log(ProjectStatus.inProgress);
let projectStatus = ProjectStatus.inProgress;
if (projectStatus === "Project is in Progress") {
    console.log("Project is being delayed");
}


//interface
interface StudentDetails {
    studentName: string,
    studentRollNo: number
}
let a: StudentDetails = { studentName: "Yeswanth", studentRollNo: 1 }

interface ProjectDetailsInterface {
    ProjectFullName: string,
    ProjectFullDescription: string,
    ProjectStack: string[],
    projectFeatures: string[],
    projectTeamSize?: number //optional property
}
console.log("Student Details: ", a);
let myProject: ProjectDetailsInterface = {
    ProjectFullName: "AI Resume Builder",
    ProjectFullDescription: "An AI-powered resume builder that helps users create professional resumes quickly and easily.",
    ProjectStack: ["GEMINI AI API", "HTML", "CSS", "JavaScript", "TypeScript", "Node.js"],
    projectFeatures: ["Resume Parsing", "Template Selection", "Real-time Collaboration"]
}

console.log("My Project: ", myProject);

//functions
function addTwoNumbers(a: number, b: number): number {
    return a + b;
}

console.log("Addition of 2 and 3 is: " + addTwoNumbers(2, 3));
console.log("Addition of 2 and 3 is: " + addTwoNumbers(5, 4));
function Intro(name: string, clz: string, studyingIn: number): number {
    console.log("I am " + name + " from " + clz + " studying in " + studyingIn + " year.");
    return 1;
}

function Trail(raiseError: boolean): void {
    try {
        if (raiseError) {
            throw new Error("An error occurred");
        }
        else {
            console.log("No Error");
        }
    } catch (ex) {
        console.log('Error Caught:', ex);
    }
}
Trail(false);
Trail(true);

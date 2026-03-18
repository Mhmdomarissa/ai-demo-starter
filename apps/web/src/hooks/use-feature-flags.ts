export function useFeatureFlags() {
  return {
    enableAuth: process.env.NEXT_PUBLIC_ENABLE_AUTH === "true",
    enableRag: process.env.NEXT_PUBLIC_ENABLE_RAG === "true",
    enableStorage: process.env.NEXT_PUBLIC_ENABLE_STORAGE !== "false",
    enableBackgroundJobs: process.env.NEXT_PUBLIC_ENABLE_BACKGROUND_JOBS === "true"
  };
}

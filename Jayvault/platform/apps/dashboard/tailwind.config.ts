import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}", "./lib/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#080909",
        panel: "rgba(18,20,21,0.78)",
        line: "rgba(240,236,224,0.14)",
        gold: "#e8d8ad",
        mint: "#9ff1dc"
      },
      boxShadow: {
        cinematic: "0 22px 70px rgba(0,0,0,0.35)"
      },
      borderRadius: {
        system: "8px"
      }
    }
  },
  plugins: []
};

export default config;


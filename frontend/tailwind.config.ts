import type { Config } from "tailwindcss";
const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}", "./lib/**/*.{ts,tsx}"],
  theme: { extend: { colors: { navy: {950:"#07182e",900:"#0b1f3a",800:"#122c4f",700:"#1b3a63"}, teal2:{600:"#0e7c7b",500:"#12948f",50:"#e6f4f3"} }, fontFamily:{sans:["Inter","system-ui","-apple-system","Segoe UI","Roboto","sans-serif"]} } },
  plugins: [],
};
export default config;

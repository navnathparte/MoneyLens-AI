import express from "express";
import cors from "cors";
import helmet from "helmet";
import morgan from "morgan";
import dotenv from "dotenv";
import documentRoutes from "./routes/document.routes";
import { connectDatabase } from "./config/database";

dotenv.config();

const app = express();

app.use(helmet());
app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(morgan("dev"));

app.get("/health", (_req, res) => {
  res.status(200).json({
    success: true,
    service: "moneylens-node-api",
    message: "MoneyLens AI Node API is running",
  });
});

app.use("/api/v1/documents", documentRoutes);

const PORT = process.env.PORT || 5050;

const startServer = async () => {
  await connectDatabase();

  app.listen(PORT, () => {
    console.log(`MoneyLens Node API running on port ${PORT}`);
  });
};

startServer();

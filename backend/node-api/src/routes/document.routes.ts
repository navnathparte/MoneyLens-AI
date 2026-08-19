import { Router } from "express";

import { upload } from "../config/upload";
import { uploadDocument } from "../controllers/document.controller";

const router = Router();

router.post("/upload", upload.single("document"), uploadDocument);

export default router;

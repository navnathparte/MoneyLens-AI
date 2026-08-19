import { v4 as uuidv4 } from "uuid";
import path from "path";

import {
  DocumentModel,
  DocumentStatus,
  DocumentType,
} from "../models/document.model";

interface CreateDocumentInput {
  originalFileName: string;
  storedFileName: string;
  filePath: string;
  mimeType: string;
  fileSize: number;
}

export const createDocument = async (input: CreateDocumentInput) => {
  const documentId = uuidv4();

  const document = await DocumentModel.create({
    documentId,
    originalFileName: input.originalFileName,
    storedFileName: input.storedFileName,
    filePath: path.normalize(input.filePath),
    mimeType: input.mimeType,
    fileSize: input.fileSize,
    documentType: DocumentType.UNKNOWN,
    status: DocumentStatus.UPLOADED,
  });

  return document;
};

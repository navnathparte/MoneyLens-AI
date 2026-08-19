import mongoose, { Document, Schema } from "mongoose";

export enum DocumentType {
  UNKNOWN = "unknown",
  BANK_STATEMENT = "bank_statement",
  CREDIT_CARD_STATEMENT = "credit_card_statement",
  RECEIPT = "receipt",
  INVOICE = "invoice",
  BILL = "bill",
  SALARY_SLIP = "salary_slip",
}

export enum DocumentStatus {
  UPLOADED = "uploaded",
  PROCESSING = "processing",
  PROCESSED = "processed",
  FAILED = "failed",
}

export interface IDocument extends Document {
  documentId: string;
  originalFileName: string;
  storedFileName: string;
  filePath: string;
  mimeType: string;
  fileSize: number;
  documentType: DocumentType;
  status: DocumentStatus;
  createdAt: Date;
  updatedAt: Date;
}

const documentSchema = new Schema<IDocument>(
  {
    documentId: {
      type: String,
      required: true,
      unique: true,
      index: true,
    },

    originalFileName: {
      type: String,
      required: true,
    },

    storedFileName: {
      type: String,
      required: true,
    },

    filePath: {
      type: String,
      required: true,
    },

    mimeType: {
      type: String,
      required: true,
    },

    fileSize: {
      type: Number,
      required: true,
    },

    documentType: {
      type: String,
      enum: Object.values(DocumentType),
      default: DocumentType.UNKNOWN,
    },

    status: {
      type: String,
      enum: Object.values(DocumentStatus),
      default: DocumentStatus.UPLOADED,
    },
  },
  {
    timestamps: true,
  },
);

export const DocumentModel = mongoose.model<IDocument>(
  "Document",
  documentSchema,
);

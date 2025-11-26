// Smart API client - automatically uses static data when no backend is available
import { Product, ProductList, Category } from '@/types';
import axios from 'axios';

// Import static data API
import { productApi as staticProductApi, categoryApi as staticCategoryApi } from './staticApi';

// Determine if we should use static data (no backend configured)
const USE_STATIC_DATA = !process.env.NEXT_PUBLIC_API_URL || process.env.NEXT_PUBLIC_API_URL === '';

// For dynamic API (when backend is available)
let dynamicProductApi: typeof staticProductApi | null = null;
let dynamicCategoryApi: typeof staticCategoryApi | null = null;

if (!USE_STATIC_DATA) {
  // Only create API client if backend is configured

  const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

  const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
      'Content-Type': 'application/json',
    },
  });

  dynamicProductApi = {
    getAll: async (params?: {
      skip?: number;
      limit?: number;
      category_id?: number;
      is_featured?: boolean;
      is_bestseller?: boolean;
    }): Promise<ProductList> => {
      const response = await api.get<ProductList>('/products', { params });
      return response.data;
    },

    getById: async (id: number): Promise<Product> => {
      const response = await api.get<Product>(`/products/${id}`);
      return response.data;
    },

    getBySlug: async (slug: string): Promise<Product> => {
      const response = await api.get<Product>(`/products/slug/${slug}`);
      return response.data;
    },
  };

  dynamicCategoryApi = {
    getAll: async (): Promise<Category[]> => {
      const response = await api.get<Category[]>('/categories');
      return response.data;
    },

    getById: async (id: number): Promise<Category> => {
      const response = await api.get<Category>(`/categories/${id}`);
      return response.data;
    },

    getBySlug: async (slug: string): Promise<Category> => {
      const response = await api.get<Category>(`/categories/slug/${slug}`);
      return response.data;
    },
  };
}

// Export the appropriate API based on configuration
export const productApi = USE_STATIC_DATA ? staticProductApi : dynamicProductApi!;
export const categoryApi = USE_STATIC_DATA ? staticCategoryApi : dynamicCategoryApi!;

// Log which mode we're in (only in development)
if (typeof window !== 'undefined' && process.env.NODE_ENV === 'development') {
  console.log(`[API] Using ${USE_STATIC_DATA ? 'STATIC' : 'DYNAMIC'} data source`);
}

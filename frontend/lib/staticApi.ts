import { Product, ProductList, Category } from '@/types';
import productsData from '@/data/products.json';
import categoriesData from '@/data/categories.json';

// Static data API for Vercel deployment (no backend needed)

export const productApi = {
  getAll: async (params?: {
    skip?: number;
    limit?: number;
    category_id?: number;
    is_featured?: boolean;
    is_bestseller?: boolean;
  }): Promise<ProductList> => {
    let products = [...productsData] as Product[];

    // Filter by category
    if (params?.category_id) {
      products = products.filter(p => p.category_id === params.category_id);
    }

    // Filter by featured
    if (params?.is_featured !== undefined) {
      products = products.filter(p => p.is_featured === params.is_featured);
    }

    // Filter by bestseller
    if (params?.is_bestseller !== undefined) {
      products = products.filter(p => p.is_bestseller === params.is_bestseller);
    }

    // Pagination
    const skip = params?.skip || 0;
    const limit = params?.limit || 100;
    const paginatedProducts = products.slice(skip, skip + limit);

    return {
      products: paginatedProducts,
      total: products.length,
      page: Math.floor(skip / limit) + 1,
      page_size: limit,
    };
  },

  getById: async (id: number): Promise<Product> => {
    const product = productsData.find(p => p.id === id);
    if (!product) {
      throw new Error(`Product ${id} not found`);
    }
    return product as Product;
  },

  getBySlug: async (slug: string): Promise<Product> => {
    const product = productsData.find(p => p.slug === slug);
    if (!product) {
      throw new Error(`Product with slug "${slug}" not found`);
    }
    return product as Product;
  },
};

export const categoryApi = {
  getAll: async (): Promise<Category[]> => {
    return categoriesData as Category[];
  },

  getById: async (id: number): Promise<Category> => {
    const category = categoriesData.find(c => c.id === id);
    if (!category) {
      throw new Error(`Category ${id} not found`);
    }
    return category as Category;
  },

  getBySlug: async (slug: string): Promise<Category> => {
    const category = categoriesData.find(c => c.slug === slug);
    if (!category) {
      throw new Error(`Category with slug "${slug}" not found`);
    }
    return category as Category;
  },
};

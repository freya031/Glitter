export interface Category {
  id: number;
  name: string;
  slug: string;
  description?: string;
  created_at: string;
  updated_at?: string;
}

export interface Product {
  id: number;
  name: string;
  slug: string;
  description: string;
  price: number;
  material?: string;
  category_id: number;
  main_image: string;
  images?: string;
  stock: number;
  is_featured: boolean;
  is_bestseller: boolean;
  created_at: string;
  updated_at?: string;
  category?: Category;
}

export interface ProductList {
  products: Product[];
  total: number;
  page: number;
  page_size: number;
}

export interface CartItem {
  product: Product;
  quantity: number;
}

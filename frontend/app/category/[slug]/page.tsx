'use client';

import { useEffect, useState, use } from 'react';
import Link from 'next/link';
import ProductCard from '@/components/ProductCard';
import { productApi, categoryApi } from '@/lib/api';
import { Product, Category } from '@/types';

export default function CategoryPage({ params }: { params: Promise<{ slug: string }> }) {
  const resolvedParams = use(params);
  const [products, setProducts] = useState<Product[]>([]);
  const [category, setCategory] = useState<Category | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchData() {
      try {
        const categoryData = await categoryApi.getBySlug(resolvedParams.slug);
        setCategory(categoryData);

        const productsData = await productApi.getAll({
          category_id: categoryData.id,
          limit: 100
        });
        setProducts(productsData.products);
      } catch (error) {
        console.error('Error fetching data:', error);
      } finally {
        setLoading(false);
      }
    }

    fetchData();
  }, [resolvedParams.slug]);

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary"></div>
      </div>
    );
  }

  if (!category) {
    return (
      <div className="container-custom py-20 text-center">
        <h1 className="text-2xl font-bold mb-4">Category not found</h1>
        <Link href="/products" className="btn-primary">
          Back to Products
        </Link>
      </div>
    );
  }

  return (
    <div className="container-custom py-12">
      <div className="text-center mb-12">
        <h1 className="font-serif text-4xl md:text-5xl font-bold mb-4">
          {category.name}
        </h1>
        {category.description && (
          <p className="text-gray-600 max-w-2xl mx-auto">
            {category.description}
          </p>
        )}
      </div>

      {products.length === 0 ? (
        <div className="text-center py-20">
          <p className="text-gray-600 text-lg">No products found in this category</p>
          <Link href="/products" className="btn-primary mt-6 inline-block">
            View All Products
          </Link>
        </div>
      ) : (
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6 md:gap-8">
          {products.map((product) => (
            <ProductCard key={product.id} product={product} />
          ))}
        </div>
      )}
    </div>
  );
}

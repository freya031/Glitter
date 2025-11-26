import Link from 'next/link';
import Image from 'next/image';
import { Product } from '@/types';

interface ProductCardProps {
  product: Product;
}

export default function ProductCard({ product }: ProductCardProps) {
  // Use the image path directly from product data (already in /images/products/)
  const imageUrl = product.main_image;

  return (
    <Link href={`/products/${product.slug}`} className="group">
      <div className="relative aspect-square overflow-hidden bg-gray-100 rounded-sm mb-4">
        <Image
          src={imageUrl}
          alt={product.name}
          fill
          className="object-cover group-hover:scale-105 transition-transform duration-500"
          sizes="(max-width: 768px) 50vw, (max-width: 1200px) 33vw, 25vw"
        />
        {product.is_bestseller && (
          <div className="absolute top-3 left-3 bg-primary text-white text-xs px-3 py-1 rounded-sm">
            BESTSELLER
          </div>
        )}
      </div>
      <div>
        <h3 className="text-sm font-medium text-gray-900 mb-1 group-hover:text-gray-600 transition-colors">
          {product.name}
        </h3>
        {product.material && (
          <p className="text-xs text-gray-500 mb-2">{product.material}</p>
        )}
        <p className="text-base font-semibold">${product.price.toFixed(2)}</p>
      </div>
    </Link>
  );
}

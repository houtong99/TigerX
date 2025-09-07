-- TigerX Rebalance schema (txr_*)
CREATE TABLE IF NOT EXISTS txr_cfg_rules (
  rule_id INT IDENTITY PRIMARY KEY,
  name NVARCHAR(200) NOT NULL,
  doi_src_upper INT NOT NULL,
  doi_dst_lower INT NOT NULL,
  min_transfer_qty INT NOT NULL,
  created_at DATETIME2 DEFAULT SYSUTCDATETIME()
);

CREATE TABLE IF NOT EXISTS txr_ops_transfer_order (
  id NVARCHAR(40) PRIMARY KEY,
  as_of_date DATE NOT NULL,
  status NVARCHAR(32) NOT NULL,
  created_at DATETIME2 DEFAULT SYSUTCDATETIME()
);

CREATE TABLE IF NOT EXISTS txr_ops_transfer_order_line (
  order_id NVARCHAR(40) NOT NULL,
  sku NVARCHAR(64) NOT NULL,
  src_store NVARCHAR(32) NOT NULL,
  dst_store NVARCHAR(32) NOT NULL,
  qty INT NOT NULL,
  estimated_profit DECIMAL(18,2) NULL,
  CONSTRAINT PK_txr_ops_transfer_order_line PRIMARY KEY (order_id, sku, src_store, dst_store)
);

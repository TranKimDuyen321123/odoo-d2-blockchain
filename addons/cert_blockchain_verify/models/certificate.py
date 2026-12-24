import hashlib
import uuid
from odoo import fields, models
from odoo.exceptions import UserError


class DigitalCertificate(models.Model):
    _name = 'd2.digital.certificate'
    _description = 'Chung chi & Hoc lieu so (Xac thuc Blockchain)'
    _rec_name = 'code'

    code = fields.Char(
        string='Ma chung chi / hoc lieu',
        required=True,
        copy=False,
        default=lambda self: f"CERT-{uuid.uuid4().hex[:6].upper()}",
    )
    title = fields.Char(string='Ten chung chi / hoc lieu', required=True)
    holder_name = fields.Char(string='Nguoi nhan / Tac gia', required=True)
    doc_type = fields.Selection(
        [
            ('certificate', 'Chung chi so'),
            ('material', 'Hoc lieu so'),
        ],
        string='Loai tai lieu',
        default='certificate',
        required=True,
    )
    issue_date = fields.Date(string='Ngay cap', default=fields.Date.context_today)
    content_data = fields.Text(string='Noi dung / Metadata goc')
    attachment_file = fields.Binary(string='File dinh kem')
    attachment_name = fields.Char(string='Ten file')

    data_hash = fields.Char(string='Ma bam SHA-256', readonly=True, copy=False)
    tx_hash = fields.Char(string='Transaction Hash', readonly=True, copy=False)
    block_timestamp = fields.Datetime(string='Thoi gian ghi nhan', readonly=True, copy=False)
    state = fields.Selection(
        [
            ('draft', 'Ban nhap'),
            ('anchored', 'Da ghi Blockchain'),
            ('valid', 'Hop le'),
            ('tampered', 'Bi thay doi'),
            ('revoked', 'Da thu hoi'),
        ],
        string='Trang thai xac thuc',
        default='draft',
        readonly=True,
    )

    def _compute_current_hash(self):
        self.ensure_one()
        raw = (
            f"{self.code}|{self.title}|{self.holder_name}|"
            f"{self.doc_type}|{self.issue_date}|{self.content_data or ''}"
        )
        return hashlib.sha256(raw.encode('utf-8')).hexdigest()

    def action_anchor_blockchain(self):
        for rec in self:
            rec.data_hash = rec._compute_current_hash()
            rec.tx_hash = "0x" + hashlib.sha256(
                f"{rec.data_hash}:{uuid.uuid4()}".encode('utf-8')
            ).hexdigest()
            rec.block_timestamp = fields.Datetime.now()
            rec.state = 'anchored'

    def action_verify_integrity(self):
        for rec in self:
            if not rec.data_hash:
                raise UserError('Chua co ma bam tren Blockchain. Hay bam Ghi len Blockchain truoc!')
            rec.state = 'valid' if rec._compute_current_hash() == rec.data_hash else 'tampered'

    def action_revoke(self):
        for rec in self:
            rec.state = 'revoked'